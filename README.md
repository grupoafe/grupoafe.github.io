# AFE Arquitectura y Valuación · sitio web

Sitio de una sola página. No necesita servidor ni base de datos. Todo el contacto se hace por WhatsApp.

## Archivos

- `index.html` — el sitio completo. Es el único archivo que hay que subir.
- `src/index.template.html` — la versión editable: textos, estilos y animaciones.
- `assets/` — logo e isométrico en SVG.
- `build.py` — vuelve a generar `index.html` a partir de la plantilla, con los SVG ya incrustados (`python3 build.py`).

## Antes de publicar

1. Cambiar el número de WhatsApp en `const WHATSAPP = '52…'`, dentro del `<script>`.
2. Sustituir los datos marcados en amarillo (`class="pending"`): cifras, días de atención, cédula, registro de perito, cobertura y formas de pago.
3. Agregar el enlace al aviso de privacidad.

## Dónde se editan los contenidos

Los textos de la guía de trámites, los servicios y las preguntas frecuentes están en el `<script>`, en `TRAMITES`, `SERVICIOS` y `FAQ`.
