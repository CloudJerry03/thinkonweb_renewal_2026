"""Build site/index.html from site/src.html by inlining the logo SVGs as data URIs."""
import base64, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT = os.path.join(ROOT, 'brand', 'kit')

def data_uri(path):
    with open(path, 'rb') as f:
        return 'data:image/svg+xml;base64,' + base64.b64encode(f.read()).decode()

with open(os.path.join(ROOT, 'site', 'src.html'), encoding='utf-8') as f:
    html = f.read()
html = (html.replace('{{LOGO}}', data_uri(os.path.join(KIT, 'logo', 'thinkonweb-horizontal-color.svg')))
            .replace('{{LOGO_WHITE}}', data_uri(os.path.join(KIT, 'logo', 'thinkonweb-horizontal-white.svg')))
            .replace('{{FAVICON}}', data_uri(os.path.join(KIT, 'web', 'favicon.svg'))))
with open(os.path.join(ROOT, 'site', 'index.html'), 'w', encoding='utf-8') as f:
    f.write(html)
print('wrote site/index.html')
