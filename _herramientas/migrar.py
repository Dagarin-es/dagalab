import re,os,shutil,glob,html
S="/home/claude/dagarin-es"; O="/home/claude/dagalab-repo"
A=S+"/agendario/docs/web"
def put(path,text):
    os.makedirs(os.path.dirname(path),exist_ok=True); open(path,"w",encoding="utf-8").write(text)
def links(s):
    s=s.replace('https://dagarin.es/agendario/#','/agendario/#')
    for a,b in [(r'https://dagarin\.es/agendario/viaje/?','/agendario/viaje/'),(r'https://dagarin\.es/agendario/privacidad/?','/agendario/privacidad/'),
      (r'https://dagarin\.es/agendario_en/?','/agendario/en/'),(r'https://dagarin\.es/agendario(?![\w\-_/])/?','/agendario/'),(r'https://dagarin\.es/agendario/(?=["\'])','/agendario/'),
      (r'https://dagarin\.es/agendario-lite(?=[/"\'#?<\s])/?','/agendario-lite/'),(r'https://dagarin\.es/regalario/?','/regalario/'),(r'https://dagarin\.es/[Pp][Vv][Ee][Mm]on/?','/pvemon/'),(r'https://dagarin\.es/mementos/?(?=["\'])','/mementos/'),
      (r'https://dagarin\.es/dagalab/?','/')]:
        if b=='/pvemon/' and not os.path.exists(O+'/pvemon/index.html'): continue
        s=re.sub(a,b,s)
    return s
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
<meta property="og:title" content="{title}">
<meta property="og:url" content="https://dagalab.es{url}">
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
os.makedirs(O+"/agendario/img",exist_ok=True)
for f in glob.glob(A+"/img/*"): shutil.copy(f,O+"/agendario/img/")
os.makedirs(O+"/agendario/manual",exist_ok=True)
shutil.copy(S+"/agendario/apps/web/public/manual/Agendario-Manual.pdf",O+"/agendario/manual/")
def ag(src,out,lang,title,desc,url):
    s=open(A+"/"+src,encoding="utf-8").read()
    s=s.replace("https://dagarin.es/wp-content/uploads/agendario/Agendario-Manual.pdf","/agendario/manual/Agendario-Manual.pdf")
    s=s.replace('shotsBase: "https://dagarin.es/wp-content/uploads/agendario/"','shotsBase: "/agendario/img/"')
    s=re.sub(r'(\n\s*manual: )""',r'\1"/agendario/manual/Agendario-Manual.pdf"',s)
    s=re.sub(r"^\s*<!--.*?-->","",s,count=1,flags=re.S)
    put(O+out+"index.html",page(links(s),lang,title,desc,url))
ag("agendario-landing.html","/agendario/","es","Agendario · Tu agenda y diario de contactos, en tu servidor","Contactos, llamadas, citas, fechas importantes y regalos. Autoalojado, con app Android y web.","/agendario/")
ag("agendario_en.html","/agendario/en/","en","Agendario · Your contacts diary, on your own server","Contacts, calls, appointments, important dates and gifts. Self-hosted, with Android and web apps.","/agendario/en/")
ag("agendario-viaje.html","/agendario/viaje/","es","Agendario · Un viaje personal","La historia de cómo nació Agendario.","/agendario/viaje/")
ag("regalario-landing.html","/regalario/","es","Regalario · El diario de tus regalos","Ideas, listas de deseos y regalos dentro de Agendario.","/regalario/")
# privacidad
import markdown
md=open(S+"/agendario/docs/privacidad.md",encoding="utf-8").read()
body='<main style="max-width:760px;margin:0 auto;padding:40px 22px 80px"><p><a href="/agendario/">← Agendario</a></p>'+markdown.markdown(md,extensions=["tables"])+'</main>'
put(O+"/agendario/privacidad/index.html",page(links(body),"es","Agendario · Política de privacidad","Política de privacidad de Agendario.","/agendario/privacidad/",
 "body{font-family:Inter,system-ui,sans-serif;line-height:1.65;color:#1e1b3a;background:#fafbff}a{color:#4338ca}table{border-collapse:collapse;display:block;overflow-x:auto}td,th{border:1px solid #e4e6f0;padding:6px 10px;text-align:left}"))
# Mementos
os.makedirs(O+"/mementos/img",exist_ok=True)
for f in glob.glob(S+"/mementos/landing/uploads/mementos/*"): shutil.copy(f,O+"/mementos/img/")
s=open(S+"/mementos/landing/mementos.html",encoding="utf-8").read()
s=re.sub(r"^\s*<!--.*?-->","",s,count=1,flags=re.S).replace("https://dagarin.es/wp-content/uploads/mementos/","/mementos/img/")
put(O+"/mementos/index.html",page(links(s),"es","Mementos · Lo que escuchas, ves y lees, convertido en recuerdos","Podcasts, música, series, películas y libros en una app, con diario y resumen.","/mementos/"))

s=open(O+"/index.html",encoding="utf-8").read(); put(O+"/index.html",links(s))
