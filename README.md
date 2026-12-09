# Little Maestro

App para aprender piano: lecciones, partituras que avanzan solas y juego
libre, con teclado MIDI o con el teclado de la pantalla.

**Abrir:** https://yaircardenas.github.io/little-piano/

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

## Repertorio y villancicos

En el selector de canciones, **Quitar** oculta la canción en este navegador.
**Quitadas** permite restaurarla; el progreso se conserva. También se puede
abrir el selector desde **Administrar repertorio** en el mapa de lecciones.

Los villancicos incluyen descarga MIDI individual y un paquete completo:
[Villancicos-corregidos.zip](midi/Villancicos-corregidos.zip).
[Revisión musical y fuentes](midi/REVISION.md).

Para reconstruir los diez MIDI y sus entradas del catálogo: `python tools/build_carols.py`.
Para comprobar los MIDI con el importador real y probar Quitar/Restaurar:
`node tools/verify_carols.cjs`. No necesitan dependencias adicionales.
Para contrastar las cuatro transcripciones de fuentes y los compases de los
ocho arreglos nuevos: `python tools/verify_sources.py`.
