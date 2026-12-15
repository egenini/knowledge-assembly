# Revisar una transcripción

Una transcripción es el texto que un agente o una persona escribió a partir de un archivo que no es texto plano: un documento escaneado, una imagen, una grabación, la regla de una planilla. Cuando es *interpretada*, una persona la revisa antes de que un requisito la cite.

## Antes de empezar

- El identificador del pedido, y el archivo que el agente te pide revisar.
- Saber qué dice el archivo: sos quien lo pidió, o alguien que conoce el tema.

## Pasos

1. Abrí el original y su transcripción, `ARCHIVO.md` al lado, en `originals/`.
2. Comprobá que la transcripción dice lo que dice el original: no falta ninguna regla, cifra, pantalla ni pedido, y no se agregó nada.
3. Decile al agente qué corregir, o corregí el texto vos.
4. Cuando está bien, escribí tu nombre en `reviewed-by` y la fecha en `reviewed-on`, en el encabezado de la transcripción, o pedíselo al agente.
5. Cuando nadie puede leer un archivo (su fidelidad es `unread`), escribí en la transcripción un resumen de lo que dice, o decile al agente que no hace falta.

## Resultado

`check` deja de informar la transcripción, y los requisitos pueden citarla.

## Problemas frecuentes

| Mensaje | Qué hacer |
|---|---|
| `REQ-NNN: ARCHIVO.md es interpretada y nadie la revisó (reviewed-by); los requisitos la citan solo después de revisarla.` | Revisala con estos pasos. |
| `REQ-NNN: ARCHIVO no se leyó; la persona lo resume o lo descarta antes de que el pedido quede analizado.` | Escribí su resumen o decí que no hace falta (paso 5). |
| `REQ-NNN: ARCHIVO.md se hizo sobre otra versión de ARCHIVO; rehacela y corré transcription --refresh.` | El original cambió después de la transcripción. Pedile al agente que la rehaga, y revisala de nuevo. |
| `REQ-NNN: la referencia UBICACIÓN cambió desde que se recibió; revisá su transcripción.` | Cambió el archivo guardado en otro lugar. Decidí con el agente si el pedido cambia; revisá la transcripción. |
