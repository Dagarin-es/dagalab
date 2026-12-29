# Web de DagaLab (dagalab.es)

Sitio estático en GitHub Pages (rama main, raíz). Este repositorio es público: nada privado aquí.

## Reglas
- Cada proyecto toca solo su carpeta: /agendario/ y /regalario/ (Agendario), /pvemon/ (PVEMon y BCKMon), /mementos/, /agendario-lite/.
- `git pull` antes de `git push`.
- Enlaces internos relativos a la raíz (/agendario/…). Imágenes y manuales dentro de la carpeta de su proyecto. Rutas en minúsculas.
- Portada: cuadrante de apps (`#apps`) bajo la presentación, con el diseño «carteles con cinta» (elegido por Daniel el 28-12-2026, sin animaciones); PVEMon, BCKMon y Atalaya van juntas abajo en el panel «Familia Centinela»; cada icono salta a la sección de su app en la propia portada. Rebotica enlaza a /rebotica/ (desde el 28-12-2026, sin sección propia en la portada). App nueva = añadirla al cuadrante.
- Todas las páginas llevan arriba la pastilla «Parte de DagaLab» con enlace a la portada. El pie puede seguir enlazando a dagarin.es.
- /rebotica/ y /batalla/ (votación Mementos vs Rebotica) se editan aquí. La votación usa un Apps Script cuya dirección va en `CONTADOR` (batalla/index.html).
- SEO: cada página con título, descripción, canonical, Open Graph, tarjeta de Twitter y JSON-LD (`seo()` en migrar.py para las generadas). Página nueva = añadirla a sitemap.xml.
- Google Search Console: propiedad de dominio `dagalab.es` (cuenta de Daniel). El JSON-LD es `WebPage`, no `SoftwareApplication`: Google exige valoraciones para ese tipo y sin ellas lo marca como error. Agendario es/en van enlazadas con `hreflang` (`IDIOMAS` en migrar.py).
- No borrar CNAME ni .nojekyll. Responder a Daniel en español.
- No tocar nada de dagarin.es (el blog) sin que Daniel lo pida.

## Estado (27-12-2026)
Hecho: portada, /agendario/ (+en, viaje, privacidad, manual), /regalario/, /mementos/, /pvemon/ (BCKMon y Atalaya incluidos) y /agendario-lite/ (+completa, privacidad, manual). Enlaces a las páginas antiguas de dagarin.es corregidos.
Las webs, imágenes y manuales de Agendario, Regalario, Agendario Lite (rama `lite`), PVEMon/BCKMon y Mementos viven en sus repositorios y aquí se generan con `python3 _herramientas/migrar.py` (repos clonados junto a este; la rama `lite` en `../ag-lite`). Para actualizar un solo proyecto: `python3 _herramientas/migrar.py agendario|lite|mementos|pvemon`. Se edita allí, no aquí (la portada sí se edita aquí). Se comprueba con `_herramientas/check.py`.

## Pendiente
1. Redirigir dagarin.com a https://dagalab.es (sin tocar su correo).
2. Más adelante: redirigir las páginas antiguas de dagarin.es (las de privacidad pueden estar enlazadas desde la Play Store) y hacer que las skills de publicación de cada proyecto actualicen aquí web y manuales.
