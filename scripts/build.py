"""Rebuild calculator.html from data/inputs.csv and company.yaml. Run: python3 scripts/build.py"""
import csv, json, html
from pathlib import Path
root = Path(__file__).resolve().parent.parent
inputs = list(csv.DictReader(open(root/'data/inputs.csv', encoding='utf-8')))
cfg = dict(l.split(': ',1) for l in (root/'company.yaml').read_text(encoding='utf-8').splitlines() if ': ' in l and not l.startswith('#'))
cfg = {k: v.strip().strip('"') for k, v in cfg.items()}
page = (root/'scripts/template.html').read_text(encoding='utf-8')
page = page.replace('{{INPUTS}}', json.dumps(inputs).replace('<', '\\u003c'))
for k, v in cfg.items():
    page = page.replace('{{%s}}' % k, html.escape(v))
assert '{{' not in page, 'unfilled label'
for name in ('calculator.html', 'index.html'):
    (root/name).write_text(page, encoding='utf-8')
print('calculator.html and index.html written')
