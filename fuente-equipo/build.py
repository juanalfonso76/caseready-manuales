import asyncio, base64, re, sys, markdown
from pathlib import Path
from playwright.async_api import async_playwright

HERE = Path(__file__).parent
LOGO = (HERE / 'logo.svg').read_text()
LOGO = re.sub(r'<\?xml[^>]*>', '', LOGO)
LOGO_URI = 'data:image/svg+xml;base64,' + base64.b64encode((HERE / 'logo.svg').read_bytes()).decode()

T = {
 'es': dict(title='Manual de CaseReady Equipo', sub='Para firmas · Alta e invitaciones · Equipo y roles · Marca · Suscripción y pagos · Privacidad y soporte',
            ver='Versión del portal v17.79 · 25 de diciembre de 2026', toc='Contenido', note='Apoyo documental, no asesoría legal. Toda conclusión requiere revisión del profesional autorizado. Las capturas usan datos ficticios.',
            pg='Página', file='CaseReady Equipo - Manual para firmas (ES).pdf'),
 'en': dict(title='CaseReady Team Guide', sub='For firms · Onboarding and invitations · Team and roles · Branding · Subscription and payments · Privacy and support',
            ver='Portal version v17.79 · December 25, 2026', toc='Contents', note='Document support, not legal advice. Every conclusion requires review by an authorized professional. Screenshots use fictitious data.',
            pg='Page', file='CaseReady Team - Firm Guide (EN).pdf'),
}

def img(m):
    name, cap = m.group(1), m.group(2)
    uri = 'data:image/png;base64,' + base64.b64encode((HERE / name).read_bytes()).decode()
    return f'<figure><img src="{uri}" alt="{cap}"><figcaption>{cap}</figcaption></figure>'

def build_html(lang):
    t = T[lang]
    md = (HERE / f'{lang}.md').read_text()
    body = markdown.markdown(md, extensions=['tables'])
    body = re.sub(r'<p>\[\[IMG ([^|]+)\|(.+?)\]\]</p>', img, body)
    heads = re.findall(r'<h2>(.+?)</h2>', body)
    toc = ''.join(f'<li><span>{h.split(". ",1)[0]}</span>{h.split(". ",1)[1]}</li>' for h in heads)
    # pill styling for stamp words in tables
    for word, cls in [('Coincide (verde)', 'g'), ('No coincide (rojo)', 'r'), ('Pendiente (ámbar)', 'a'), ('Match (green)', 'g'), ('Mismatch (red)', 'r'), ('Pending (amber)', 'a'), ('Verificada en eCFR (verde)', 'g'), ('Párrafo no encontrado (rojo)', 'r'), ('Texto citado no coincide (rojo)', 'r'), ('No existe en eCFR / Sección derogada (rojo)', 'r'), ('Verificar en fuente oficial (ámbar)', 'a'), ('Sin verificar (ámbar)', 'a'), ('Verified in eCFR (green)', 'g'), ('Paragraph not found (red)', 'r'), ('Quoted text does not match (red)', 'r'), ('Not in eCFR / Section removed (red)', 'r'), ('Check the official source (amber)', 'a'), ('Not verified (amber)', 'a')]:
        body = body.replace(f'<td>{word}</td>', f'<td><span class="pill {cls}">{word}</span></td>')
    body = re.sub(r'<p><strong>([^<]+)</strong></p>', r'<p class="subhead">\1</p>', body)
    body = re.sub(r'<h2>(\d+)\. (.+?)</h2>', r'<h2><span class="num">\1</span>\2</h2>', body)
    full = f'''<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><style>
@page {{ size: Letter; margin: 0.8in 0.75in 0.85in; }}
:root {{ --gold:#f4ba2c; --gold2:#ffd25e; --ink:#253047; --dark:#20242c; --muted:#5b667a; --line:#e2e6ec; --cream:#fffaf0; }}
* {{ box-sizing: border-box; }}
body {{ font-family: Inter, sans-serif; color: var(--ink); font-size: 10.6pt; line-height: 1.55; margin: 0; }}
.cover {{ height: 11in; width: 8.5in; background: linear-gradient(160deg,#323946 0%,#1b1f26 70%); color: #fff; padding: 1.1in 0.9in 0.8in; position: relative; page-break-after: always; overflow: hidden; }}
.cover::after {{ content:''; position:absolute; right:-1.6in; top:-1.2in; width:5in; height:5in; border-radius:50%; background: radial-gradient(circle, rgba(244,186,44,.22), rgba(244,186,44,0) 70%); }}
.brand {{ display:flex; align-items:center; gap:22px; }}
.brand img {{ width: 112px; height: 112px; border-radius: 24px; }}
.word {{ font-size: 40pt; font-weight: 700; letter-spacing: -1px; line-height: 1; }}
.word b {{ color: var(--gold); }}
.by {{ font-size: 12pt; color: #c9ced8; margin-top: 6px; }}
.cover h1 {{ font-size: 34pt; line-height: 1.12; margin: 1.5in 0 14px; font-weight: 700; letter-spacing: -.5px; }}
.cover .bar {{ width: 90px; height: 6px; background: var(--gold); border-radius: 3px; margin-bottom: 20px; }}
.cover .sub {{ font-size: 14pt; color: #e3e6ec; }}
.cover .toc {{ margin-top: .7in; border-top: 1px solid rgba(255,255,255,.18); padding-top: 18px; }}
.cover .toc h3 {{ font-size: 9pt; letter-spacing: 2px; text-transform: uppercase; color: var(--gold); margin: 0 0 10px; }}
.cover .toc ol {{ list-style: none; padding: 0; margin: 0; columns: 2; column-gap: 28px; }}
.cover .toc li {{ font-size: 10.5pt; color: #e8ebf0; margin: 0 0 8px; break-inside: avoid; }}
.cover .toc li span {{ display:inline-block; width: 22px; height: 22px; line-height: 22px; text-align:center; border-radius: 6px; background: rgba(244,186,44,.18); color: var(--gold2); font-weight: 700; font-size: 9pt; margin-right: 9px; }}
.cover .foot {{ position: absolute; left: .9in; right: .9in; bottom: .7in; display:flex; justify-content: space-between; font-size: 9pt; color: #aab2c0; border-top: 1px solid rgba(255,255,255,.12); padding-top: 12px; }}
h2 {{ font-size: 17pt; margin: 30px 0 12px; padding-bottom: 8px; border-bottom: 2px solid var(--gold); display:flex; align-items:center; gap: 12px; page-break-after: avoid; letter-spacing: -.2px; }}
h2 .num {{ display:inline-flex; align-items:center; justify-content:center; width: 32px; height: 32px; border-radius: 8px; background: var(--dark); color: var(--gold); font-size: 14pt; flex: none; }}
section.first h2 {{ margin-top: 0; }}
p {{ margin: 0 0 9px; }}
p.subhead {{ display:block; font-size: 11.5pt; color: var(--dark); margin-top: 14px; padding-left: 9px; border-left: 3px solid var(--gold); page-break-after: avoid; }}
ul, ol {{ margin: 0 0 10px; padding-left: 22px; }}
li {{ margin-bottom: 4px; }}
ol li::marker {{ color: #b8860b; font-weight: 700; }}
ul li::marker {{ color: var(--gold); }}
table {{ width: 100%; border-collapse: separate; border-spacing: 0; margin: 10px 0 16px; font-size: 9.4pt; border: 1px solid var(--line); border-radius: 10px; overflow: hidden; page-break-inside: avoid; }}
th {{ background: var(--dark); color: #fff; text-align: left; font-weight: 600; padding: 8px 10px; }}
th:first-child {{ border-left: 4px solid var(--gold); }}
td {{ padding: 7px 10px; border-top: 1px solid var(--line); vertical-align: top; }}
tr:nth-child(even) td {{ background: #f7f8fa; }}
td:first-child {{ font-weight: 600; }}
.pill {{ display:inline-block; padding: 2px 9px; border-radius: 20px; font-size: 8.6pt; font-weight: 700; white-space: nowrap; }}
.pill.g {{ background:#e3f4e8; color:#1d6b38; }} .pill.r {{ background:#fde6e6; color:#9b1c1c; }} .pill.a {{ background:#fff1d6; color:#8a5a00; }}
figure {{ margin: 12px 0 18px; page-break-inside: avoid; }}
figure img {{ width: 100%; max-height: 7.6in; object-fit: contain; object-position: left top; border: 1px solid var(--line); border-radius: 10px; box-shadow: 0 6px 18px rgba(19,35,61,.12); background:#fff; }}
figcaption {{ font-size: 8.8pt; color: var(--muted); margin-top: 6px; padding-left: 10px; border-left: 3px solid var(--gold); }}
code {{ font-size: 9pt; }}
.end {{ margin-top: 26px; padding: 14px 16px; background: var(--cream); border: 1px solid #f0dca8; border-left: 4px solid var(--gold); border-radius: 10px; font-size: 9.4pt; color: var(--muted); page-break-inside: avoid; }}
</style></head><body>
<div class="cover">
 <div class="brand"><img src="{LOGO_URI}"><div><div class="word">Case<b>Ready</b></div><div class="by" style="color:#f4ba2c;font-weight:700;letter-spacing:2px">{"EQUIPO" if lang=="es" else "TEAM"}</div><div class="by">by formspreparer.com</div></div></div>
 <h1>{t["title"]}</h1><div class="bar"></div><div class="sub">{t["sub"]}</div>
 <div class="toc"><h3>{t["toc"]}</h3><ol>{toc}</ol></div>
 <div class="foot"><span>{t["ver"]}</span><span>formspreparer.com/caseready</span></div>
</div>
<!--SPLIT--><section class="first">{body}</section>
<div class="end">{t["note"]}</div>
</body></html>'''
    pre, rest = full.split('<div class="cover">', 1)
    cover_div, after = rest.split('<!--SPLIT-->', 1)
    return pre.replace('</head>','<style>@page{size:8.5in 11in;margin:0}</style></head>') + '<div class="cover">' + cover_div + '</body></html>', pre + after

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for lang in ['es', 'en']:
            t = T[lang]
            cover_html, body_html = build_html(lang)
            (HERE / f'{lang}-cover.html').write_text(cover_html); (HERE / f'{lang}-body.html').write_text(body_html)
            hdr = f'''<div style="width:100%;font-family:Inter,sans-serif;font-size:7.5pt;color:#5b667a;padding:0 0.75in;display:flex;justify-content:space-between;align-items:center"><span><img src="{LOGO_URI}" style="width:13px;height:13px;border-radius:3px;vertical-align:-3px;margin-right:5px"><b style="color:#253047">Case<span style="color:#d99a0b">Ready</span></b> · {t["title"]}</span><span>formspreparer.com</span></div>'''
            ftr = f'''<div style="width:100%;font-family:Inter,sans-serif;font-size:7.5pt;color:#5b667a;padding:0 0.75in;display:flex;justify-content:space-between"><span style="border-top:2px solid #f4ba2c;padding-top:3px">CaseReady by formspreparer.com</span><span>{t["pg"]} <span class="pageNumber"></span> / <span class="totalPages"></span></span></div>'''
            pg = await b.new_page()
            await pg.goto((HERE / f'{lang}-cover.html').as_uri()); await pg.wait_for_timeout(300)
            await pg.pdf(path=str(HERE / 'cover.pdf'), width='8.5in', height='11in', print_background=True, margin=dict(top='0', bottom='0', left='0', right='0'))
            await pg.goto((HERE / f'{lang}-body.html').as_uri()); await pg.wait_for_timeout(300)
            await pg.pdf(path=str(HERE / 'body.pdf'), format='Letter', print_background=True, display_header_footer=True,
                         header_template=hdr, footer_template=ftr, margin=dict(top='0.8in', bottom='0.85in', left='0.75in', right='0.75in'))
            from pypdf import PdfWriter, PdfReader
            w = PdfWriter()
            for part in ['cover.pdf', 'body.pdf']:
                for page in PdfReader(str(HERE / part)).pages: w.add_page(page)
            OUTDIR = HERE / 'out'; OUTDIR.mkdir(exist_ok=True); out = OUTDIR / t['file']
            w.add_metadata({'/Title': 'CaseReady · ' + t['title'], '/Author': 'CaseReady by formspreparer.com'})
            with open(out, 'wb') as fh: w.write(fh)
            print(out)
        await b.close()

asyncio.run(main())
