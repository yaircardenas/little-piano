# Revisión de los villancicos — diciembre de 2026

Se conservaron los arreglos 901 y 902 que el usuario identificó como correctos.
Se reconstruyeron los otros ocho con la melodía completa de una estrofa y su
estribillo cuando corresponde, y un acompañamiento nuevo de bajo sencillo.
Son arreglos didácticos, no transcripciones de una interpretación comercial.

| Canción | Problema encontrado en el catálogo anterior | Cambio |
|---|---|---|
| Silent Night | No se identificó un defecto que justificase cambiar el arreglo aceptado. | Mismas alturas, duraciones y digitaciones; posiciones explícitas y exportación MIDI. |
| Jingle Bells (Two Hands) | No se identificó un defecto que justificase cambiar el arreglo aceptado. | Se conserva el estribillo de 16 compases, incluidas sus simplificaciones. |
| Deck the Halls | Solo 8 compases; se repetía el inicio, faltaba la sección central y casi todo se convertía en negras. | 16 compases, puntillos, corcheas, sección central y cierre completos. |
| Joy to the World | 13 compases y fraseo diferente de ANTIOCH; faltaban figuraciones y repeticiones internas. | Melodía de ANTIOCH de Mutopia en Do, con valores duplicados de 2/4 a 4/4: 19 compases. |
| We Wish You a Merry Christmas | Corcheas convertidas en negras y blancas; no aparecía «Good tidings». | Anacrusa, estrofa y estribillo; 16 compases equivalentes. |
| Good King Wenceslas | 8 compases: tras la primera frase aparecían saltos de octava y faltaban la repetición inicial y la última sección. | Forma completa de 17 compases en Sol; melodía entre Re4 y Re5. |
| O Christmas Tree | 12 compases; alturas y duraciones diferentes de O TANNENBAUM y sección central incompleta. | Anacrusa y forma completa de 16 compases en Sol, con sus notas repetidas y puntillos. |
| O Come, O Come, Emmanuel | Fragmento de 8 compases; faltaban gran parte de la estrofa y el estribillo. | VENI EMMANUEL completo en Mi menor, anacrusa y estribillo «Rejoice». |
| The First Noel | 13 compases; frase inicial alterada y estribillo omitido. | Anacrusa, estrofa y estribillo: 24 compases equivalentes en Do. |
| Away in a Manger | 12 compases con frases truncadas; la melodía no seguía de forma consistente una de sus dos variantes conocidas. | Se eligió explícitamente MUELLER, de James R. Murray (1887), en Do. Se corrigió la atribución anterior a Kirkpatrick, autor de la otra melodía, CRADLE SONG. |

Las dos manos de los diez arreglos anteriores sumaban la misma duración.
La duración total igual no garantiza que las frases ni la armonía sean correctas.
Los nuevos bajos respetan las anacrusas: entran en el primer tiempo del compás
completo y terminan junto con la melodía. La mano izquierda de Away in a Manger
está una octava más abajo para evitar cruces con su melodía grave.

## Fuentes de las melodías

- [Mutopia: ANTIOCH, fuente LilyPond y MIDI, dominio público](https://www.mutopiaproject.org/ftp/HandelGF/antioch/).
  Se usó la voz soprano, transpuesta de Re a Do, duplicando sus duraciones.
- [Open Hymnal Project, edición 2026.11 en ABC](https://openhymnal.org/OpenHymnal2026.11.abc):
  O Come O Come Emmanuel (n.º 47, fuente ULCA 1917), Away In A Manger
  (n.º 58, MUELLER, fuente 1919), The First Noel (n.º 80, fuente 1911).
  Estas entradas identifican sus melodías y ediciones como dominio público.
  Se tomó la melodía superior y se escribió un bajo más sencillo.
- [Colección de villancicos en ABC, publicada en 2006](https://www.chiffandfipple.com/t/a-selection-of-carols-in-abc/43255):
  Deck the Halls (n.º 4), Good King Wenceslaus (n.º 12) y O Tannenbaum (n.º 20).
  Son melodías tradicionales; los bajos de la aplicación son nuevos.
- [We Wish You a Merry Christmas, transcripción ABC de Thornton Rose, 2001](https://abcnotation.com/tunePage?a=trillian.mit.edu%2F~jc%2Fmusic%2Fabc%2Fmirror%2Ftroseandassociates.com%2Fabc%2FWeWishYouAMerryChristmas%2F0000):
  melodía tradicional en Sol, incluida la sección «Good tidings».

## Archivos y comprobaciones

Cada MIDI es un archivo estándar tipo 1, con resolución de 480 ticks por negra:
una pista de tempo/compás, una de mano derecha y una de mano izquierda, canales
separados y sonido de piano. Las notas duran exactamente el valor escrito;
la aplicación aplica su articulación habitual al reproducirlas.

Se verifican el inicio y final de cada nota, los compases y anacrusas,
la igualdad de las notas entre el catálogo y la reimportación MIDI, y la
conservación de los dos primeros arreglos. Estas son comprobaciones de datos y
de funcionamiento; no sustituyen una revisión auditiva de un profesor de piano.

## Botón Quitar

En el selector de canciones, **Quitar** oculta una canción del repertorio de
este navegador (para todos sus perfiles). No borra los MIDI ni el progreso.
**Quitadas** permite restaurarla en su posición original. La preferencia
permanece después de recargar la aplicación.
