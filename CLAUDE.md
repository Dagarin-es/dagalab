# Web de DagaLab (dagalab.es)

Sitio estático en GitHub Pages (rama main, raíz). Este repositorio es público: nada privado aquí.

## Reglas
- Cada proyecto toca solo su carpeta: /agendario/ y /regalario/ (Agendario), /pvemon/ (PVEMon y BCKMon), /mementos/, /agendario-lite/.
- `git pull` antes de `git push`.
- Enlaces internos relativos a la raíz (/agendario/…). Imágenes y manuales dentro de la carpeta de su proyecto. Rutas en minúsculas.
- No borrar CNAME ni .nojekyll. Responder a Daniel en español.
- No tocar nada de dagarin.es (el blog) sin que Daniel lo pida.

## Estado (27-12-2026)
Hecho: portada, /agendario/ (+en, viaje, privacidad, manual), /regalario/, /mementos/, /pvemon/ (BCKMon y Atalaya incluidos) y /agendario-lite/ (+completa, privacidad, manual). Enlaces a las páginas antiguas de dagarin.es corregidos.
/agendario/privacidad/ está al día aquí (2-12-2026), pero docs/privacidad.md del repo Agendario es anterior: actualizarlo allí antes de volver a ejecutar migrar.py, o lo pisará.
Agendario y Mementos se generan desde sus repos con _herramientas/migrar.py (rutas del entorno de trabajo: ajustarlas). Se comprueba con _herramientas/check.py.
/pvemon/ sale de docs/landing/landing-PVEMon.html (repo PVEMon) con shotsBase "/pvemon/img/" y los manuales en /pvemon/manual/.
/agendario-lite/ se copió de WordPress: a partir de ahora se edita aquí.

## Pendiente
1. Cuando dagalab.es resuelva: activar Enforce HTTPS; después redirigir dagarin.com a https://dagalab.es (sin tocar su correo).
2. Más adelante: redirigir las páginas antiguas de dagarin.es (las de privacidad pueden estar enlazadas desde la Play Store) y hacer que las skills de publicación de cada proyecto actualicen aquí web y manuales.
