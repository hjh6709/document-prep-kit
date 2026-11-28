"""Synthetic tests; never load real customer material. Run in dev env only."""
from pathlib import Path
import fitz, re, os, shutil, tempfile, json
from playwright.sync_api import sync_playwright, expect
root=Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as tmp, sync_playwright() as p:
 out=Path(tmp); exe=os.environ.get('CHROMIUM_PATH') or shutil.which('chromium'); b=p.chromium.launch(headless=True,**({'executable_path':exe} if exe else {})); c=b.new_context(offline=True,accept_downloads=True); page=c.new_page(); errors=[];network=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None); page.on('dialog',lambda d:d.accept())
 try:
  page.goto((root/'tools/transaction-print.html').as_uri(),wait_until='load'); assert page.locator('#editorTable tbody tr').count()==1; mode='file://'
 except Exception as e:
  page.close();page=c.new_page();page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:network.append(r.url) if r.url.startswith(('http:','https:')) else None);page.on('dialog',lambda d:d.accept());page.set_content((root/'tools/transaction-print.html').read_text(encoding='utf-8'));mode='set_content (local file access unavailable)'
 page.evaluate('()=>{window.__prints=0; window.print=()=>window.__prints++;return null}');page.click('#print');assert page.evaluate('window.__prints')==0
 page.pdf(path=str(out/'blocked.pdf'),prefer_css_page_size=True);assert '자료 입력 및 원본 대조' in fitz.open(out/'blocked.pdf')[0].get_text()
 combined=fitz.open()
 for name,n in [('bank',6),('securities',4),('timeline',10),('files',2)]:
  page.select_option('#mode',name);page.click('#sample');assert page.locator('#printTable tbody tr').count()==n
  assert page.locator('#labeldemo').inner_text()=='가상 실습 자료 · 제출 금지'
  page.check('#confirmed');page.click('#print');assert page.locator('body').evaluate("e=>e.classList.contains('ready')")
  page.pdf(path=str(out/f'{name}.pdf'),prefer_css_page_size=True);d=fitz.open(out/f'{name}.pdf');assert len(d)==1;pg=d[0];assert abs(pg.rect.width-841.89)<2 and abs(pg.rect.height-595.28)<2;assert '가상 실습 자료' in pg.get_text() and 'PDF 인쇄' not in pg.get_text();combined.insert_pdf(d)
  if name=='bank':assert '1,200,000' in pg.get_text() or '1200000' in pg.get_text()
  page.click('#reset');assert page.locator('#printTable tbody tr').count()==0
 # stress cases, preserve exactly the row IDs and order, repeated header per page
 page.select_option('#mode','bank')
 page.locator('details summary').click()
 for n in [10,100,300]:
  text='\n'.join(f'2026-11-02\t가상 은행\tROW-{i:03d}\t1,200,000\t0\t1,200,000\t가상원본.pdf / {i}행' for i in range(1,n+1))
  page.fill('#tsv',text);page.click('#paste');assert page.locator('#printTable tbody tr').count()==n;assert not page.is_checked('#confirmed');page.check('#confirmed');page.pdf(path=str(out/f'stress-{n}.pdf'),prefer_css_page_size=True);d=fitz.open(out/f'stress-{n}.pdf');alltext='\n'.join(pg.get_text() for pg in d);assert re.findall(r'ROW-\d{3}',alltext)==[f'ROW-{i:03d}' for i in range(1,n+1)];assert all('거래일시' in pg.get_text() for pg in d);assert all(abs(pg.rect.width-841.89)<2 and abs(pg.rect.height-595.28)<2 for pg in d)
  for pg in d:
   for block in pg.get_text('blocks'):
    if re.fullmatch(r'\s*\d+ / \d+\s*',block[4]): continue
    assert block[0]>=25 and block[2]<=pg.rect.width-25 and block[1]>=30 and block[3]<=pg.rect.height-30,(n,block,pg.rect)
  print(f'{n} rows: {len(d)} pages, exact ordered rows and repeated headers')
 # invalid paste must not destroy content; save/load round trip
 page.fill('#tsv','wrong\tcolumn count');page.click('#paste');assert page.locator('#printTable tbody tr').count()==300
 with page.expect_download() as dl:page.click('#save')
 fn=out/'saved.json';dl.value.save_as(fn);assert len(json.loads(fn.read_text())['rows'])==300
 page.click('#reset');assert not page.is_checked('#confirmed');page.locator('#file').set_input_files(str(fn));expect(page.locator('#printTable tbody tr')).to_have_count(300,timeout=10000);assert not page.is_checked('#confirmed')
 page.locator('#editorTable tbody tr').first.locator('input').last.fill('');page.check('#confirmed');assert not page.locator('body').evaluate("e=>e.classList.contains('ready')")
 page.locator('#editorTable tbody tr').first.locator('input').last.fill('가상원본.pdf');page.check('#confirmed');page.locator('#editorTable tbody tr').first.locator('input').nth(2).fill('<script>alert(1)</script>');assert not page.is_checked('#confirmed');assert page.locator('#printTable tbody tr').first.locator('td').nth(2).inner_text()=='<script>alert(1)</script>'
 assert not errors and not network,(errors,network)
 if os.getenv('KIT_DEMO_PDF'):
  combined.save(os.environ['KIT_DEMO_PDF'],garbage=4,deflate=True)
 print('PASS: '+mode+'; 4 sample layouts, print gate, invalid paste, JSON roundtrip, exact rows, no HTTP or script errors');b.close()
