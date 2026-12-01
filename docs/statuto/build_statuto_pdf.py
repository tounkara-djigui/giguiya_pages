"""Genera frontend/public/docs/statuto-aspcmt-giguiya.pdf da STATUTO.md (richiede: pip install markdown, Chrome/Chromium)."""
import base64
import pathlib
import subprocess
import sys

import markdown

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[1]
OUT = ROOT / 'frontend/public/docs/statuto-aspcmt-giguiya.pdf'

body = markdown.markdown((HERE / 'STATUTO.md').read_text(encoding='utf-8').split('\n', 1)[1],
                         extensions=['sane_lists'], lazy_ol=False)
logo = base64.b64encode((ROOT / 'frontend/public/images/logo-emblem.png').read_bytes()).decode()

css = """
@page { size: A4; margin: 20mm 20mm 22mm 20mm;
  @bottom-left { content: "Statuto ASPCMT – GIGUIYA"; font-size: 7.5pt; color: #8a7a5a; }
  @bottom-right { content: "Pag. " counter(page); font-size: 7.5pt; color: #8a7a5a; } }
@page :first { margin: 0; @bottom-left { content: none; } @bottom-right { content: none; } }
* { box-sizing: border-box; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: 'DejaVu Serif', 'Liberation Serif', Georgia, serif; color: #1d1a16; font-size: 10.5pt; line-height: 1.55; text-align: justify; hyphens: auto; }
.cover { height: 296mm; padding: 34mm 26mm; display: flex; flex-direction: column; justify-content: space-between; background: #12100d; color: #f3ead7; page-break-after: always; text-align: left; }
.cover img { width: 38mm; border-radius: 2mm; }
.kicker { font-family: 'DejaVu Sans', sans-serif; color: #c9a24a; letter-spacing: .28em; text-transform: uppercase; font-size: 9pt; }
.cover h1 { font-size: 34pt; margin: 8mm 0 3mm; line-height: 1.1; color: #f3ead7; }
.cover .name { font-size: 14pt; color: #d8cbb0; line-height: 1.4; }
.bar { height: 2px; width: 42mm; background: #c9a24a; margin: 9mm 0; }
.meta { font-family: 'DejaVu Sans', sans-serif; font-size: 8.8pt; color: #b9ab8f; border-top: 1px solid #3a332a; padding-top: 5mm; line-height: 1.6; }
h2 { font-size: 13pt; color: #12100d; margin: 8mm 0 3mm; padding-bottom: 1.5mm; border-bottom: 1.5px solid #c9a24a; page-break-after: avoid; text-align: left; }
h2:first-child { margin-top: 0; }
ol { padding-left: 7mm; margin: 0 0 2mm; }
ol > li { margin: 1.6mm 0; padding-left: 1mm; }
ul { padding-left: 6mm; margin: 1.5mm 0; list-style: none; }
ul > li { position: relative; margin: 1mm 0; }
ul > li::before { content: "–"; position: absolute; left: -4.5mm; color: #a8842f; }
li { orphans: 2; widows: 2; }
"""

html = f"""<!doctype html><html lang="it"><head><meta charset="utf-8"><title>Statuto ASPCMT – GIGUIYA</title><style>{css}</style></head><body>
<section class="cover">
  <div><img src="data:image/png;base64,{logo}" alt=""></div>
  <div>
    <div class="kicker">Associazione di promozione sociale</div>
    <h1>Statuto</h1>
    <div class="name">Associazione per la Solidarietà e la Promozione<br>della Cultura del Mali di Torino – GIGUIYA<br><strong>ASPCMT – GIGUIYA</strong></div>
    <div class="bar"></div>
  </div>
  <div class="meta">Sede legale: Corso Casale 97, 10132 Torino · C.F. 97886490016<br>
  Testo approvato all'unanimità dall'assemblea straordinaria del 27/07/2023 e registrato presso l'Agenzia delle Entrate,
  Ufficio Territoriale Torino 1, il 27/07/2023 al n. 2817.<br>Copia informativa del testo statutario.</div>
</section>
<main>{body}</main>
</body></html>"""

tmp = HERE / '_statuto.html'
tmp.write_text(html, encoding='utf-8')
browser = sys.argv[1] if len(sys.argv) > 1 else 'chromium'
subprocess.run([browser, '--headless=new', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer',
                f'--print-to-pdf={OUT}', tmp.as_uri()], check=True)
tmp.unlink()
print('PDF creato:', OUT)
