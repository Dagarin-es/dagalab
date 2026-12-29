import re,os,shutil,glob,html,sys,json
# Las webs, imágenes y manuales salen de los repositorios de cada proyecto, clonados junto a este:
# agendario (main), agendario en la rama lite (carpeta ag-lite), pvemon y mementos.
O=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S=os.environ.get("REPOS",os.path.dirname(O))
A=S+"/agendario/docs/web"
# Sin argumentos se genera todo. Para uno solo: migrar.py agendario|lite|mementos|pvemon
# (cada uno necesita únicamente su propio repositorio clonado)
TODOS=("agendario","lite","mementos","pvemon")
SEL=sys.argv[1:] or list(TODOS)
if set(SEL)-set(TODOS): sys.exit("Proyectos válidos: "+", ".join(TODOS))
def put(path,text):
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,"w",encoding="utf-8").write(text)
def links(s):
    # las fuentes usan direcciones completas; aquí los enlaces internos van desde la raíz
    return s.replace("https://dagalab.es/","/")
def sin_comentario(s):
    return re.sub(r"^\s*<!--.*?-->","",s,count=1,flags=re.S)
def seo(lang,title,desc,url):
    ld={"@context":"https://schema.org","@type":"WebPage","name":title,"description":desc,"url":"https://dagalab.es"+url,"inLanguage":lang,"publisher":{"@type":"Organization","name":"DagaLab","url":"https://dagalab.es/"}}
    return f'''
<meta property="og:type" content="website">
<meta property="og:locale" content="{'en_US' if lang=='en' else 'es_ES'}">
<meta property="og:site_name" content="DagaLab">
<meta property="og:description" content="{desc}">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>{IDIOMAS if url in ("/agendario/","/agendario/en/") else ""}'''
# La página de Agendario existe en dos idiomas: cada una se lo indica a Google
IDIOMAS="".join(f'''
<link rel="alternate" hreflang="{l}" href="https://dagalab.es{u}">''' for l,u in (("es","/agendario/"),("en","/agendario/en/"),("x-default","/agendario/")))
def page(body,lang,title,desc,url,extra=""):
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="https://dagalab.es{url}">
<link rel="icon" href="/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<meta property="og:title" content="{title}">
<meta property="og:url" content="https://dagalab.es{url}">{seo(lang,title,desc,url)}
<meta property="og:image" content="https://dagalab.es/img/og.png">
<link rel="stylesheet" href="/fonts/fonts.css">
<style>html{{scroll-behavior:smooth}}body{{margin:0}}{extra}</style>
</head>
<body>
{body}
</body>
</html>
'''
# fuentes comunes
idx=open(O+"/index.html",encoding="utf-8").read()
faces="\n".join(re.findall(r"@font-face\{[^}]*\}",idx)).replace("url(fonts/","url(")
put(O+"/fonts/fonts.css",faces+"\n")
# Agendario y Regalario comparten imágenes
if "agendario" in SEL:
    os.makedirs(O+"/agendario/img",exist_ok=True)
    for f in glob.glob(A+"/img/*"): shutil.copy(f,O+"/agendario/img/")
    os.makedirs(O+"/agendario/manual",exist_ok=True)
    shutil.copy(S+"/agendario/apps/web/public/manual/Agendario-Manual.pdf",O+"/agendario/manual/")
    def ag(src,out,lang,title,desc,url):
        s=sin_comentario(open(A+"/"+src,encoding="utf-8").read())
        put(O+out+"index.html",page(links(s),lang,title,desc,url))
    ag("agendario-landing.html","/agendario/","es","Agendario · Tu agenda y diario de contactos, en tu servidor","Agenda de contactos y diario autoalojados: llamadas, citas, fechas importantes y regalos en tu propio servidor, con web y app para Android. Gratis y de código abierto.","/agendario/")
    ag("agendario_en.html","/agendario/en/","en","Agendario · Your contacts diary, on your own server","Self-hosted address book and diary: contacts, calls, appointments, important dates and gifts on your own server, with web and Android apps. Free and open source.","/agendario/en/")
    ag("agendario-viaje.html","/agendario/viaje/","es","Agendario · Un viaje personal","La historia de cómo nació Agendario: muchos años buscando una buena app de contactos hasta acabar haciendo una agenda a medida, que ahora puede ser también la tuya.","/agendario/viaje/")
    ag("regalario-landing.html","/regalario/","es","Regalario · El diario de tus regalos","El diario de regalos de Agendario: apunta ideas, lo que compras, lo que regalas y lo que te regalan, y comparte tu lista de deseos con un enlace.","/regalario/")
    # privacidad
    import markdown
    PASTILLA='<a class="dagalab" href="/" title="Un proyecto de DagaLab" style="display:flex;align-items:center;gap:10px;width:fit-content;background:#fff;border:1px solid #dde1ee;border-radius:999px;padding:8px 18px;margin:0 0 18px 0;text-decoration:none;box-shadow:0 8px 20px -12px rgba(30,27,75,.35)"><span style="color:#4a5070;font-size:16px;font-weight:600;line-height:1;white-space:nowrap">Parte de</span><img src="/agendario/img/dagalab.webp" alt="DagaLab" style="display:block;height:30px;width:auto;margin:0"></a>'
    md=open(S+"/agendario/docs/privacidad.md",encoding="utf-8").read()
    body='<main style="max-width:760px;margin:0 auto;padding:40px 22px 80px">'+PASTILLA+'<p><a href="/agendario/">← Agendario</a></p>'+markdown.markdown(md,extensions=["tables"])+'</main>'
    put(O+"/agendario/privacidad/index.html",page(links(body),"es","Agendario · Política de privacidad","Política de privacidad de Agendario: qué datos se guardan en tu servidor, con qué servicios se conecta y cómo borrarlos.","/agendario/privacidad/",
     "body{font-family:Inter,system-ui,sans-serif;line-height:1.65;color:#1e1b3a;background:#fafbff}a{color:#4338ca}table{border-collapse:collapse;display:block;overflow-x:auto}td,th{border:1px solid #e4e6f0;padding:6px 10px;text-align:left}"))
# Mementos
if "mementos" in SEL:
    os.makedirs(O+"/mementos/img",exist_ok=True)
    for f in glob.glob(S+"/mementos/landing/uploads/mementos/*"): shutil.copy(f,O+"/mementos/img/")
    os.makedirs(O+"/mementos/manual",exist_ok=True)
    shutil.copy(S+"/mementos/landing/manual/Mementos-Manual.pdf",O+"/mementos/manual/")
    s=sin_comentario(open(S+"/mementos/landing/mementos.html",encoding="utf-8").read())
    # la cabecera (canonical, Open Graph) necesita direcciones completas; solo se cambia el cuerpo
    cab,cuerpo=open(S+"/mementos/landing/privacidad/index.html",encoding="utf-8").read().split("<body>",1)
    put(O+"/mementos/privacidad/index.html",cab+"<body>"+links(cuerpo))
    put(O+"/mementos/index.html",page(links(s),"es","Mementos · Lo que escuchas, ves y lees, convertido en recuerdos","Pódcast, música, series, películas y libros en una sola app para Android, con diario y resúmenes de tu año hechos con tus propios datos. Muy pronto.","/mementos/"))
# PVEMon y BCKMon
if "pvemon" in SEL:
    P=S+"/pvemon/docs/landing"
    for d in ("img","manual"):
        os.makedirs(O+"/pvemon/"+d,exist_ok=True)
        for f in glob.glob(P+"/"+d+"/*"): shutil.copy(f,O+"/pvemon/"+d+"/")
    s=links(sin_comentario(open(P+"/landing-PVEMon.html",encoding="utf-8").read()))
    s=re.sub(r'(data-manual-link(?:="")? )href="#"',r'\1href="/pvemon/manual/PVEMon-BCKMon-Manual.pdf"',s)
    s=re.sub(r'(data-manual-link-en(?:="")? )href="#"',r'\1href="/pvemon/manual/PVEMon-BCKMon-Manual-EN.pdf"',s)
    put(O+"/pvemon/index.html",page(s,"es","PVEMon + BCKMon · Tu Proxmox y tus copias de un vistazo","Monitor autoalojado para tu homelab: vigila Proxmox, máquinas virtuales, contenedores Docker y copias de seguridad, con avisos y app para Android. Gratis.","/pvemon/"))
# Agendario Lite (rama lite)
if "lite" in SEL:
    L=S+"/ag-lite/docs"
    for d in ("img","manual"): os.makedirs(O+"/agendario-lite/"+d,exist_ok=True)
    OG="agendario-lite-destacada-1200x630-1.png"
    for f in glob.glob(L+"/**/lite-*.webp",recursive=True)+glob.glob(L+"/**/"+OG,recursive=True): shutil.copy(f,O+"/agendario-lite/img/")
    shutil.copy(L+"/manual-lite/Agendario-Lite-Manual.pdf",O+"/agendario-lite/manual/")
    for src,url,title,desc in [
     ("lite-landing","/agendario-lite/","Agendario Lite: tu agenda, en tu móvil y solo tuya","Contactos, cumpleaños, regalos, citas y avisos en una app de Android. Sin cuentas, sin servidor y sin anuncios: tus datos se quedan en tu móvil."),
     ("lite-completa","/agendario-lite/completa/","De Agendario Lite a Agendario","Cuando Agendario Lite se te quede pequeña, pásate a Agendario con todos tus datos: qué ganas, qué necesitas y cómo hacer el cambio paso a paso."),
     ("lite-privacidad","/agendario-lite/privacidad/","Agendario Lite · Política de privacidad","Política de privacidad de Agendario Lite: tus datos se quedan en tu móvil, sin cuentas ni servidor. Qué se guarda y qué permisos usa la app.")]:
        s=links(sin_comentario(open(L+"/web/"+src+".html",encoding="utf-8").read()))
        put(O+url+"index.html",page(s,"es",title,desc,url).replace("https://dagalab.es/img/og.png","https://dagalab.es/agendario-lite/img/"+OG))
