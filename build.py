"""Arma index.html a partir de src/index.template.html, incrustando los SVG de assets/."""
import re,urllib.parse,pathlib
root=pathlib.Path(__file__).parent
t=(root/'src/index.template.html').read_text(encoding='utf-8')
logo_src=(root/'assets/logo-afe.svg').read_text(encoding='utf-8').strip()
logo=logo_src.replace('<svg width="124" height="75"','<svg role="img" aria-label="AFE Arquitectura y Valuación" width="100%"')
iso=(root/'assets/isometrico.svg').read_text(encoding='utf-8').strip().replace('<svg width="560" height="340"','<svg aria-hidden="true" focusable="false"')
paths=re.findall(r'<path d="([^"]+)"',logo_src)[:4]
def isotipo(c):
    ps=''.join(f'<path d="{d}" fill="{c}"/>' for d in paths)
    return f'<svg viewBox="0 0 65 63" fill="none" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{ps}</svg>'
arrow='<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M7 17L17 7M8 7h9v9" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
chat='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M7.9 20A9 9 0 1 0 4 16.1L2 22Z" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/></svg>'
items=['Avalúo bancario','Avalúo comercial','Avalúo para escriturar','Herencias','Peritajes judiciales','Predial','Proyecto arquitectónico','Remodelación','Construcción','Gestorías']
marq=(' &nbsp;■&nbsp; '.join(items)+' &nbsp;■&nbsp; ')*2
rep={'{{LOGO}}':logo,'{{ISO}}':iso,'{{ISOTIPO_DARK}}':isotipo('#1A1B17'),'{{ISOTIPO_LIGHT}}':isotipo('#FFFCFC'),'{{ARROW}}':arrow,'{{CHAT}}':chat,'{{MARQUEE}}':marq,'{{FAVICON}}':urllib.parse.quote(isotipo('#3C532F'))}
for k,v in rep.items(): t=t.replace(k,v)
import base64
def imgs(html,inline):
    def r(m):
        n=m.group(1); f=root/'assets/hero'/(n+'.jpg')
        return 'data:image/jpeg;base64,'+base64.b64encode(f.read_bytes()).decode() if inline else f'assets/hero/{n}.jpg'
    return re.sub(r'\{\{IMG:([\w-]+)\}\}',r,html)
site=imgs(t,False); prev=imgs(t,True)
assert '{{' not in site
(root/'index.html').write_text(site,encoding='utf-8')
(root/'preview.html').write_text(prev,encoding='utf-8')
print('index.html y preview.html listos')
