import small_ru as r,base64,json,re,zlib
src=open('small_ru.py').read();raw=zlib.decompress(base64.b85decode(re.findall("b85decode\\(b'([^']+)'",src)[1]));d={k:getattr(r,k) for k in 'P V soft cons vow letters mean freq accent'.split()};d['exceptions']=json.loads(src.split('  w={')[1].split('}.get')[0].replace("'",'"').join(['{','}']));open('core.js','w').write('const '+','.join(k+'='+json.dumps(v,ensure_ascii=False,separators=(',',':')) for k,v in d.items())+",weights=Int8Array.from(atob('"+base64.b64encode(raw).decode()+"'),c=>c.charCodeAt(0));\n"+open('engine').read())

from pathlib import Path
Path('index.html').write_text(Path('template.html').read_text().replace('@@CORE@@',Path('core.js').read_text()))
