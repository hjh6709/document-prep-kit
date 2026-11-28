from pathlib import Path
from playwright.sync_api import sync_playwright
import fitz,re,json,tempfile,os,shutil
root=Path(__file__).resolve().parents[1]
tmp=tempfile.TemporaryDirectory(prefix='document-kit-smoke-');out=Path(tmp.name)
path=root/'tools/answer-text.html'
with sync_playwright() as p:
    exe=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium')
    b=p.chromium.launch(headless=True, **({'executable_path':exe} if exe else {}))
    c=b.new_context(offline=True,accept_downloads=True)
    page=c.new_page(); errors=[];network=[]
    page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r: network.append(r.url) if r.url.startswith(('http:','https:')) else None)
    page.set_content(path.read_text(encoding="utf-8"))
    page.evaluate('()=>{window.__kitPrintCalls=0;window.print=()=>{window.__kitPrintCalls++};return null}')
    page.click('#review');assert page.evaluate('window.__kitPrintCalls||0')==0
    page.pdf(path=str(out/'blocked.pdf'),prefer_css_page_size=True)
    assert '원문 대조 체크' in fitz.open(out/'blocked.pdf')[0].get_text()
    text='실습 전용 - 제출용 아님\n사건번호: 연습-01\n2026년 11월 2일 1,200,000원\n원문 <script> & "특수문자"\n마지막 줄 END-001'
    page.fill('#whole',text);assert page.locator('#paper p').text_content()==text
    page.check('#confirmed');page.click('#review');assert page.evaluate('window.__kitPrintCalls')==1
    page.pdf(path=str(out/'short.pdf'),prefer_css_page_size=True)
    short=fitz.open(out/'short.pdf');assert len(short)==1
    assert abs(short[0].rect.width-595.28)<2 and abs(short[0].rect.height-841.89)<2
    assert 'END-001' in short[0].get_text() and '1,200,000' in short[0].get_text()
    assert '<script>' in short[0].get_text()
    long='실습 전용 - 제출용 아님\n'+'\n'.join(f'ROW-{i:03d} 2026년 11월 2일 입금액 1,200,000원 / 출금액 350,000원' for i in range(1,91))+'\nEND-999'
    page.fill('#whole',long);assert not page.is_checked('#confirmed');page.click('#review');assert page.evaluate('window.__kitPrintCalls')==1
    page.check('#confirmed');page.pdf(path=str(out/'long.pdf'),prefer_css_page_size=True)
    doc=fitz.open(out/'long.pdf');full='\n'.join(q.get_text() for q in doc)
    assert len(doc)>1 and 'END-999' in full
    assert re.findall(r'ROW-\d{3}',full)==[f'ROW-{i:03d}' for i in range(1,91)]
    for i,pg in enumerate(doc):
      assert abs(pg.rect.width-595.28)<2 and abs(pg.rect.height-841.89)<2
      for block in pg.get_text('blocks'):
       assert block[1]>120 and block[3]<765, (i,block)
    # Draft and text downloads (local only) and reload. 
    with page.expect_download() as dl: page.click('#saveText')
    f=out/'export.txt';dl.value.save_as(f);assert f.read_text()==long
    with page.expect_download() as dl: page.click('#saveDraft')
    f=out/'export.json';dl.value.save_as(f);assert json.loads(f.read_text())['whole']==long
    page.on('dialog',lambda d:d.accept())
    page.click('#clear');assert page.input_value('#whole')==''
    page.locator('#fileInput').set_input_files(str(f));page.wait_for_function("document.getElementById('whole').value.includes('END-999')");assert not page.is_checked('#confirmed')
    page.select_option('#mode','form');page.click('#review');assert not page.locator('body').evaluate("e=>e.classList.contains('ready')")
    for k,v in {'case':'연습-01','court':'가상 법원','plaintiff':'연습 원고','defendant':'연습 피고','pa':'연습 주소 A','da':'연습 주소 B','phone':'연습 연락처','date':'연습 작성일','claim':'고객 확정 예시 A','reason':'고객 확정 예시 B'}.items(): page.fill('#'+k,v)
    page.check('#confirmed');page.pdf(path=str(out/'form.pdf'),prefer_css_page_size=True)
    assert '고객 확정 예시 B' in ''.join(pg.get_text() for pg in fitz.open(out/'form.pdf'))
    # Load the shipped practice file and compare output to the shipped expected text.
    page.locator('#fileInput').set_input_files(str(root/'tests/fixtures/answer-form-demo.json'))
    page.wait_for_function("document.getElementById('case').value.includes('실습용·제출 금지')")
    assert not page.is_checked('#confirmed')
    assert page.locator('#paper').inner_text().find('법원에 제출하지 마십시오.') >= 0
    with page.expect_download() as dl: page.click('#saveText')
    f=out/'demo-export.txt';dl.value.save_as(f)
    assert f.read_text(encoding='utf-8').rstrip('\n') == (root/'tests/fixtures/answer-form-expected.txt').read_text(encoding='utf-8-sig').rstrip('\n')
    page.check('#confirmed');page.pdf(path=str(out/'practice.pdf'),prefer_css_page_size=True)
    demo_pdf=fitz.open(out/'practice.pdf'); demo_text='\n'.join(pg.get_text() for pg in demo_pdf)
    assert '1,200,000' in demo_text and '350,000' in demo_text and '제출 금지' in demo_text
    assert '어떤 내용을 어디에 넣나요?' not in demo_text
    page.click('#clear');assert page.input_value('#case')=='' and page.input_value('#reason')=='' and not page.is_checked('#confirmed')
    assert not errors and not network,(errors,network)
    print('PASS: offline; blocked/short/multi-page/form; exact 90 rows; text & JSON save/load; packaged example exact; practice cleared; no HTTP requests or JS exceptions. Long pages:',len(doc))
    page.set_content(path.read_text(encoding="utf-8"));assert page.input_value('#whole')==''
    b.close()
