<!-- source: artifacts/Request.md | source-hash: sha256:f8ef056ac59656afcde4bfdff61f9e7aee42c3a507a8b9f8c33dc54147e23dce -->
# Pedido

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | Registro |
| **Composición** | Simple |
| **Necesidad** | Conocer lo sucedido |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Análisis |
| **Roles que lo requieren** | Los roles que derivan artefactos del pedido: primero Análisis, y los que el pedido toca (Arquitectura, Diseño, Seguridad, QA) |
| **Configuración predominante** | Narrativa |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Condicional: el trabajo empieza con un pedido que trae archivos, o con un pedido que hay que poder rastrear |
| **Alcance** | Evento |
| **Ciclo de vida** | Por estados: recibido, en análisis, analizado, cerrado, descartado. Los originales no se editan; los archivos que llegan después se agregan con su fila y una entrada fechada. |
| **Soporte** | Una carpeta por pedido en la carpeta `requests/` del proyecto, con el nombre `REQ-NNN-titulo/`, con el registro `REQ-NNN.md` (Markdown con encabezado YAML), los originales en `originals/` y, junto a cada original que no es texto plano, su transcripción `ARCHIVO.md`. Lo que llega y no está registrado espera en `requests/inbox/`. |
| **Estructura** | Definida por la ficha |
| **Origen** | Recibido: los originales vienen de quien pide; el registro y las transcripciones se redactan durante la recepción |

## Descripción

El Pedido registra lo que alguien pide, con los archivos que lo acompañan: un mail, un documento, una planilla, una grabación, una maqueta, una norma (Knowledge Assembly, sección 5, Pedidos). Es el origen que citan los requisitos, la lógica de decisión y las cuestiones, y es el disparador del trabajo: lo que hay en la bandeja y cada pedido en estado `received` están pendientes, y cualquier agente se entera por los archivos, no por una herramienta.

Un script asigna el identificador, así nadie numera a mano, y guarda el hash de cada original. Lo que un agente tuvo que interpretar para leer un original (un documento escaneado, una imagen, una grabación) queda escrito como una transcripción con su fidelidad, para que otro agente sin esa capacidad trabaje con el mismo texto.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Identificador REQ-NNN, título, estado, fecha de recepción, quién pide y rol. | Descriptiva | Informativa | Encabezado | Obligatorio |
| **Pedido** | Qué se pide, quién lo pide y para qué, con las palabras de quien pide; la fecha para la que se necesita y su motivo, cuando la hay; cuando cambia un pedido anterior, cuál. | Descriptiva | Informativa | Párrafo | Obligatorio |
| **Originales** | Cada archivo recibido con su ruta, su hash y de dónde vino; un original registrado por referencia, con su ubicación y su hash cuando se puede leer; los archivos extraídos de un comprimido, cada uno con su fila. | Descriptiva | Informativa | Tabla | Condicional: el pedido trajo archivos |
| **Transcripciones** | Junto a cada original que no es texto plano, su texto con el hash del original, el método, la fidelidad (exacta, interpretada o no leída) y quién la revisó. | Descriptiva | Informativa | Un archivo por original | Condicional: un original no es texto plano |
| **Resultado** | Los requisitos, la lógica de decisión, las cuestiones y las tareas que salieron del pedido, por identificador. | Descriptiva | Informativa | Lista | Obligatorio desde el estado analizado |
| **Registro** | Entradas fechadas: recepción, archivos agregados, inicio y fin del análisis, cierre o descarte con su motivo. | Narrativa | Informativa | Entradas fechadas | Obligatorio |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | El script, al registrar | El identificador lo asignó el script, y el título nombra lo que se pide. |
| **Pedido** | Los originales; conversación con quien pide | Quien lo lee sabe qué se pide, quién, para qué y para cuándo, sin abrir los originales. |
| **Originales** | Los archivos recibidos | Cada archivo tiene su fila, y su hash coincide con el archivo. |
| **Transcripciones** | El original; una herramienta de conversión, un modelo o una persona | El hash coincide con el original; una transcripción interpretada tiene quien la revisó antes de que un requisito la cite; una no leída la resume o la descarta la persona antes de que el pedido quede analizado. |
| **Resultado** | Los artefactos derivados | Cada identificador existe y cita el pedido en su origen. |
| **Registro** | La recepción y el análisis | Cada entrada tiene su fecha y un solo hecho. |

## Reglas propias

- **El script numera.** Nadie escribe REQ-NNN a mano; lo asigna el script con un bloqueo, y su chequeo informa un identificador repetido que viene de dos ramas.
- **El disparador está en los archivos.** Lo que hay en `requests/inbox/` y cada pedido en estado `received` están pendientes. Las instrucciones del proyecto para agentes (AGENTS.md o equivalente) mandan mirarlos al empezar una sesión, y el chequeo los informa.
- **Los originales no se editan.** Una versión nueva de un archivo es otro original, que se agrega con su fila.
- **Se acepta cualquier formato.** El formato solo decide si hace falta una transcripción. Un comprimido se extrae junto a sí mismo y cada archivo sigue la regla de su formato.
- **Lo que no conviene copiar se referencia.** Un original demasiado grande para el repositorio, con datos que no deben copiarse o que vive en otro sistema se registra por referencia: su ubicación y su hash, que el chequeo compara cuando puede leerlo. Su transcripción es la copia de lo que se leyó. El proyecto fija el tamaño desde el cual un original se referencia.
- **Lo interpretado queda escrito.** Un original que no es texto plano se lee por su transcripción, así todos los agentes leen lo mismo, tengan las capacidades que tengan.
- **Los requisitos citan el pedido.** Cada artefacto que se deriva de él nombra REQ-NNN en su origen, con el lugar en el original: página, hoja y celda, minuto, pantalla.
- **Los documentos de otros dueños siguen su camino.** Un original que es un artefacto del sistema hecho fuera del marco pasa por la incorporación de artefactos existentes, y uno con otro dueño que el sistema sigue usando se registra como fuente externa.
- **Los datos sensibles quedan afuera.** Un original con secretos o datos personales que no hacen falta se registra por referencia, y su transcripción deja los datos afuera.
- **Los estados y las fidelidades se escriben en inglés.** El campo `status` toma `received`, `in-analysis`, `analyzed`, `closed` o `discarded`, y `fidelity` toma `exact`, `interpreted` o `unread`, en todos los idiomas del proyecto, para que las herramientas los lean igual.

## Ejemplo

```markdown
---
id: REQ-004
title: Facturar por remito
status: analyzed
received: 2026-12-14
requester: Ventas, Laura Pérez
role: Analysis
---

# REQ-004 · Facturar por remito

## Pedido

Ventas pide que una factura pueda reunir varios remitos del mismo cliente, para que los clientes con muchas entregas por mes reciban una sola factura. La planilla adjunta tiene los clientes y la regla de agrupación.

## Originales

| Archivo | SHA-256 | Recibido de |
|---|---|---|
| originals/mail.eml | 3f1c…a9 | requests/inbox/mail.eml |
| originals/clientes.xlsx | 77b0…12 | requests/inbox/clientes.xlsx |

## Resultado

- RF-121 · Facturar varios remitos
- LD-09 · Agrupación de remitos
- C-014 · ¿Las notas de crédito siguen la misma agrupación?

## Registro

- 2026-12-14: Se recibe con 2 archivos.
- 2026-12-14: Empieza el análisis; mail.eml transcripto (exacta), clientes.xlsx transcripto (exacta para los datos, interpretada para la regla), revisado por Laura Pérez.
- 2026-12-15: Analizado; RF-121 y LD-09 propuestos, C-014 abierta.
```

Transcripción `originals/clientes.xlsx.md`:

```markdown
---
source: clientes.xlsx
source-sha256: 77b0…12
method: exportación de cada hoja a CSV; la regla la leyó un agente
fidelity: interpreted
reviewed-by: Laura Pérez
reviewed-on: 2026-12-14
made-on: 2026-12-14
---

# Transcripción de clientes.xlsx

Hoja Clientes, en clientes.xlsx.Clientes.csv: una fila por cliente con su código y si se le factura por mes.

Hoja Regla (resumen): los remitos de un cliente mensual se agrupan por mes calendario; un remito con reclamo se factura aparte.
```

## Referencias

- ISO/IEC/IEEE 29148:2018, *Requirements engineering*: los requisitos de los interesados y su trazabilidad a la fuente.
- *AGENTS.md*: <https://agents.md/>
