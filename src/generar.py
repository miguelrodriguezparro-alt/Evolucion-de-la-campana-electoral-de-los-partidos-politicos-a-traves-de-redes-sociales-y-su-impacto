# Genera index.html: un solo archivo con todas las imágenes, tarjetas y fuentes ya escritas dentro.
import re,json,base64,html
from pathlib import Path
from urllib.parse import urlparse
from PIL import Image
R=Path(__file__).resolve().parent.parent; D=R/'src'
lee=lambda f:(D/f).read_text(encoding='utf-8')
s=lee('plantilla.html'); F=json.loads(lee('fuentes.json')); P=json.loads(lee('publicaciones.json')); G=json.loads(lee('graficos.json'))
e=lambda t:html.escape(t,quote=True)
def img(f,alt):
    w,h=Image.open(R/'img'/f).size; b=base64.b64encode((R/'img'/f).read_bytes()).decode()
    return f'<img src="data:image/{"webp" if f.endswith("webp") else "jpeg"};base64,{b}" width="{w}" height="{h}" alt="{e(alt)}">'
# Fuentes
num={}; out=[]
for cat,arr in F.items():
    out.append(f'<div class="grp"><h3>{e(cat)} <span>{len(arr)}</span></h3>')
    for i,a,t,r,u,uso in arr:
        num[i]=len(num)+1
        link=f'<a href="{e(u)}" target="_blank" rel="noopener">{e(urlparse(u).hostname.removeprefix("www."))} ↗</a>' if u else ''
        out.append(f'<div class="src" id="f-{i}"><span class="n">{num[i]}</span>{e(a)} {f"<i>{e(t)}</i> " if t else ""}{e(r)}{link}<div class="use">{e(uso)}</div></div>')
    out.append('</div>')
s=s.replace('<!--FUENTES-->','\n'.join(out)).replace('<!--NFUENTES-->',str(len(num)))
# Citas del texto
s=re.sub(r'<a class="c" data-f="([\w-]+)"></a>',lambda m:f'<a class="c" data-f="{m[1]}" href="#f-{m[1]}" title="Ver la fuente">{num[m[1]]}</a>',s)
s=re.sub(r'<a class="ci" data-f="([\w-]+)">',lambda m:f'<a class="ci" data-f="{m[1]}" href="#f-{m[1]}" title="Ver la fuente {num[m[1]]}">',s)
# Publicaciones
RED={'x':'X','tt':'TikTok','ig':'Instagram'}
TT=lee('tiktok.svg').strip()
def post(m,suelto=True):
    i=m[1]; p=P[i]; red=p['red']; tag=f'<span class="ia">{e(p["aviso"])}</span>' if p.get('aviso') else ''
    im=img(f'post-{i}.webp',f'Publicación de {p["nombre"]} en {RED[red]}, {p["fecha"]}: «{p["texto"]}»')
    cab=f'<span class="ph">{TT}<span><b>{e(p["nombre"])}</b>{e(p["usuario"])} · {e(p["fecha"])}</span></span><span class="cov">{im}</span>' if red=='tt' else im
    return f'<a class="post {red}" id="post-{i}" href="{e(p["url"])}" target="_blank" rel="noopener">{cab}<span class="ft"><span class="m">{tag}{e(p["cifra"])}</span><span class="go">Ver en {RED[red]} ↗</span></span></a>'
s=re.sub(r'<div class="pair[^>]*>.*?</div>',lambda b:re.sub(r'<!--POST ([\w-]+)-->',post,b[0]),s)
s=re.sub(r'<!--POST ([\w-]+)-->',lambda m:f'<div class="emb">{post(m)}</div>',s)
# Graficos
COL={'partidos':[('PP','#2d88d7'),('PSOE','#d23736'),('Vox','#369a4a'),('Podemos','#9578ec'),('Frente Amplio','#e76995')],
     'politicos':[('Sánchez','#d23736'),('Feijóo','#2d88d7'),('Abascal','#369a4a'),('Montero','#9578ec'),('Colau','#e76995')]}
def graf(m):
    g=G[m[1]]; leg=''.join(f'<li><i style="background:{c}"></i>{n}</li>' for n,c in COL[g['tipo']])
    return (f'<figure class="g" id="grafico-{m[1]}"><div class="gh"><h3>{e(g["titulo"])}</h3><p>{e(g["sub"])}</p><ul class="leg">{leg}</ul></div>'
      f'<div class="chart"><div class="crop">{img("grafico"+m[1]+".jpg",g["alt"])}</div></div><div class="hint">Desliza el gráfico hacia la izquierda para ver el resto</div>'
      f'<div class="gf"><figcaption>{g["pie"]}</figcaption><button class="amp" type="button">Ver gráfico entero</button></div></figure>')
s=re.sub(r'<!--GRAFICO (\d+)-->',graf,s)
# Gráficos del menú (la imagen se toma de la del texto al abrirlo, para no repetirla en el archivo)
s=s.replace('<!--NGRAFICOS-->',str(len(G))).replace('<!--MENUGRAFICOS-->',''.join(
  f'<div class="mg" data-g="{n}"><p><b>Gráfico {n}</b>{e(g["titulo"])}</p><button type="button" class="mg-v" aria-label="Ver en grande el gráfico {n}"><img alt="" width="{w}" height="{h}"></button>'
  f'<div><button type="button">Ver en grande</button><a href="#grafico-{n}">Ir al texto</a></div></div>'
  for n,g in G.items() for w,h in [Image.open(R/'img'/f'grafico{n}.jpg').size]))
# Portada
SEIS=[('sanchez','Sánchez','«Sí, soy zurdo»','sanchez-zurdo','Pedro Sánchez en el vídeo «Sí, soy zurdo»'),('feijoo','Feijóo','Montaje del PP con IA','pp-ronaldo','Feijóo rematando de chilena, en un montaje con IA del PP'),
 ('abascal','Abascal','Noche electoral','vox-noche','Santiago Abascal en la noche electoral'),('montero','Montero','Con Metrika','montero-metrika','Irene Montero abraza a la cantante Metrika'),
 ('colau','Colau','A Jordi Wild','colau','Ada Colau en su vídeo a Jordi Wild'),('rufian','Rufián','«Esta ya me la sé»','ig-reel','Gabriel Rufián en el vídeo «Esta ya me la sé»')]
s=s.replace('<!--PORTADA-->','<div class="six">'+''.join(f'<a href="#post-{h}">{img("portada-"+f+".webp",alt)}<b>{e(n)}</b><span>{e(d)}</span></a>' for f,n,d,h,alt in SEIS)+'</div>')
rest=re.findall(r'<!--\w[^>]*-->|src="img/[^"]*|data-post',s); assert not rest,rest
(R/'index.html').write_text(s,encoding='utf-8',newline='\n')
print('index.html',len(s)//1024,'KB |',s.count('src="data:image'),'imagenes |',len(num),'fuentes |',s.count('class="post '),'publicaciones |',s.count('class="g"'),'graficos')
