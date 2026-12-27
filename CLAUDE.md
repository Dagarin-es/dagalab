# Web de DagaLab (dagalab.es)

Sitio estático en GitHub Pages (rama main, raíz). Este repositorio es público: nada privado aquí.

## Reglas
- Cada proyecto toca solo su carpeta: /agendario/ y /regalario/ (Agendario), /pvemon/ (PVEMon y BCKMon), /mementos/, /agendario-lite/.
- `git pull` antes de `git push`.
- Enlaces internos relativos a la raíz (/agendario/…). Imágenes y manuales dentro de la carpeta de su proyecto. Rutas en minúsculas.
- No borrar CNAME ni .nojekyll. Responder a Daniel en español.
- No tocar nada de dagarin.es (el blog) sin que Daniel lo pida.

## Estado (27-12-2026)
Hecho: portada, /agendario/ (+en, viaje, privacidad, manual), /regalario/, /mementos/.
Generado desde los repos Agendario y Mementos con _herramientas/migrar.py (rutas del entorno de trabajo: ajustarlas) y comprobado con _herramientas/check.py.

## Pendiente
1. PVEMon: página en pvemon/docs/landing/landing-PVEMon.html (repo PVEMon). Sus capturas, iconos y manual combinado están solo en https://dagarin.es/wp-content/uploads/pvemon/ → copiar a /pvemon/img/ y ajustar shotsBase. Guías PDF también en public/manuals del repo.
2. Agendario Lite: copiar https://dagarin.es/agendario-lite/ , /completa/ y /privacidad/ (solo existen en WordPress), con sus imágenes.
3. Al terminar, cambiar en todas las páginas los enlaces que aún apuntan a dagarin.es/PVEMon y dagarin.es/agendario-lite.
4. Comparar /agendario/privacidad/ (sale de docs/privacidad.md) con la publicada en dagarin.es/agendario/privacidad.
5. Cuando dagalab.es resuelva: activar Enforce HTTPS; después redirigir dagarin.com a https://dagalab.es (sin tocar su correo).
6. Más adelante: redirigir las páginas antiguas de dagarin.es (la de privacidad puede estar enlazada desde la Play Store) y hacer que las skills de publicación de cada proyecto actualicen aquí web y manuales.
