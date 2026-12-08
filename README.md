# Little Maestro

App para aprender piano: lecciones, partituras que avanzan solas y juego
libre, con teclado MIDI o con el teclado de la pantalla.

**Abrir:** https://yaircardenas.github.io/little-maestro/

Para instalarla como aplicacion: abre ese enlace y, en el menu del
navegador, elige **Instalar aplicacion** (o *Anadir a la pantalla de
inicio*). Despues funciona sin conexion.

## Que hay aqui

| Archivo | Que es |
|---|---|
| `index.html` | La app entera, en un solo archivo |
| `sw.js` | Hace que funcione sin internet. Debe estar en la raiz |
| `assets/manifest.json` | Nombre, iconos y colores de la app instalada |
| `assets/icon-*.png` | Iconos |

La carpeta se llama `assets` y no `_assets` a proposito: GitHub Pages
ignora las carpetas que empiezan por guion bajo.

El progreso de cada alumno se guarda en el navegador del dispositivo,
no en el servidor.
