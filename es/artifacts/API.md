<!-- source: artifacts/API.md | source-hash: sha256:14fa39a1d30cdc87a2a3ab11ad3c202c988a8008a6fad9ae5d49695098343eae -->
# API

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Diseño |
| **Roles que lo requieren** | Arquitectura, Construcción, QA, Seguridad |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Obligativa |
| **Obligatoriedad** | Condicional: el sistema expone una interfaz a otros sistemas |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. Cada versión queda en el RegistroCambios. |
| **Soporte** | Especificación legible por máquina: OpenAPI, AsyncAPI, Protocol Buffers |
| **Estructura** | Definida por el formato del soporte |
| **Origen** | Redactado, o generado a partir de un modelo |

## Descripción

La API especifica la interfaz que el sistema expone a otros sistemas. Es un contrato: el sistema se compromete a cumplir lo que la API establece, y quien la consume se apoya en ese compromiso. Sus variantes son RestFul y SOAP.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Descripción general** | Qué ofrece la API y a quién está dirigida. | Expositiva | Informativa | Texto | Obligatorio |
| **Contrato** | Operaciones, mensajes, parámetros y esquemas de datos. | Descriptiva | Obligativa | Especificación OpenAPI, AsyncAPI o Protocol Buffers | Obligatorio |
| **Errores** | Los errores posibles, su significado y la respuesta esperada de quien consume. | Descriptiva | Obligativa | Tabla; esquema dentro del contrato | Obligatorio |
| **Seguridad** | Autenticación y autorización requeridas para cada operación. | Descriptiva | Apelativa | Esquema de seguridad dentro del contrato | Condicional: la API requiere identificar a quien consume |
| **Reglas de uso** | Límites de uso, idempotencia, paginación y otras condiciones que quien consume respeta. | Descriptiva | Apelativa | Lista | Condicional: la API impone condiciones de uso |
| **Versionado y compatibilidad** | Cómo se versiona la API y qué cambios mantienen la compatibilidad. | Descriptiva | Obligativa | Texto | Obligatorio |
| **Interacciones** | El orden en que se combinan las operaciones para completar un caso de uso. | Narrativa | Informativa | Diagrama de secuencia | Condicional: un caso de uso combina varias operaciones |
| **Ejemplos** | Solicitudes y respuestas completas para las operaciones principales. | Descriptiva | Informativa | Ejemplos dentro del contrato | Obligatorio |
| **Inicio rápido** | Los primeros pasos para consumir la API. | Instructivo | Apelativa | Texto paso a paso con código | Opcional |

## Correspondencia con formatos

| Bloque | OpenAPI | AsyncAPI | Protocol Buffers (gRPC) |
|---|---|---|---|
| **Descripción general** | `info.title` y `info.description` | `info.title` y `info.description` | Comentarios del archivo y del servicio |
| **Contrato** | `paths` y `components.schemas` | `channels`, `operations` y `components.messages` | `service`, `rpc` y `message` |
| **Errores** | Respuestas 4xx y 5xx de cada operación | Mensajes de respuesta de error | Códigos de estado de gRPC y detalles de error |
| **Seguridad** | `components.securitySchemes` y `security` | `components.securitySchemes` y `security` de servidores y operaciones | Documentación asociada |
| **Reglas de uso** | `description` de operaciones y extensiones | `description` de operaciones y extensiones | Comentarios |
| **Versionado y compatibilidad** | `info.version` | `info.version` | Versión en el nombre del paquete |
| **Interacciones** | `links` | `reply` de las operaciones | Métodos con flujo (*streaming*) |
| **Ejemplos** | `examples` | `examples` de los mensajes | Comentarios |
| **Inicio rápido** | `externalDocs` | `externalDocs` | Documentación asociada |

La documentación asociada es un artefacto aparte, registrado en el CatálogoArtefactos.

El identificador estable de la API (API-NN) va en el campo `info.x-artifact-id` de OpenAPI y de AsyncAPI, y en un comentario `// x-artifact-id: API-NN` del archivo de Protocol Buffers. Con ese identificador la referencian el RegistroConsumidores y el análisis de impacto, aunque cambien el título o el archivo de la especificación.

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Descripción general** | RequisitoFuncional; conversación con los consumidores | Quien no conoce el sistema entiende qué ofrece la API y a quién está dirigida. |
| **Contrato** | RequisitoFuncional; Dominio; LógicaDecisión | Cada operación responde a un RequisitoFuncional, cada esquema usa las entidades y los términos del Dominio, y el contrato pasa el validador de su formato. |
| **Errores** | LógicaDecisión; RequisitoFuncional | Cada operación declara sus errores, y quien consume sabe qué hacer ante cada uno. |
| **Seguridad** | DecisiónArquitectura; conversación con Seguridad | Cada operación declara su autenticación y su autorización. |
| **Reglas de uso** | DecisiónArquitectura; conversación con los consumidores | Quien consume conoce los límites de uso, la idempotencia y la paginación sin preguntar. |
| **Versionado y compatibilidad** | DecisiónArquitectura; RegistroConsumidores | Ante un cambio concreto, se puede decidir si rompe a los consumidores. |
| **Interacciones** | Actividades | Cada caso de uso que combina operaciones muestra su orden. |
| **Ejemplos** | Bloque Contrato | Cada operación principal tiene una solicitud y una respuesta completas, válidas según su esquema. |
| **Inicio rápido** | Bloques Contrato y Seguridad | Quien consume por primera vez hace una llamada exitosa siguiendo los pasos. |

## Reglas propias

- **Una API por especificación.** Cada especificación tiene su identificador estable API-NN, único en el proyecto, en el lugar que indica la correspondencia con formatos.
- **Lo que no tiene contrato va en otro artefacto.** Los archivos, las tablas y los elementos copiados que otro sistema consume sin una interfaz especificada se describen en un RecursoCompartido.
- **La herramienta del formato valida el contrato.** Cada formato tiene validadores propios: Redocly CLI o Spectral para OpenAPI, AsyncAPI CLI para AsyncAPI y buf para Protocol Buffers. Un contrato que no pasó por un validador se entrega diciendo que no se validó.
- **Un cambio incompatible se decide con los consumidores a la vista.** Antes de un cambio incompatible se consultan los consumidores en el RegistroConsumidores y Arquitectura analiza el impacto. Las herramientas de comparación (oasdiff para OpenAPI, `buf breaking` para Protocol Buffers) detectan los cambios incompatibles entre dos versiones. El cambio sube la versión mayor y queda en el RegistroCambios.
- **Un elemento se retira pasando por la obsolescencia.** Una operación, un mensaje o un campo que se va a dar de baja se marca antes como obsoleto, con desde cuándo, su fecha de retiro, su reemplazo o la declaración de que no lo tiene, y una nota para el consumidor (Knowledge Assembly, sección 6). Va en el soporte: `deprecated: true` con las extensiones `x-deprecated-since`, `x-retirement-date` y `x-replaced-by` (`none` cuando no tiene reemplazo) en OpenAPI y AsyncAPI; en Protocol Buffers, `option deprecated = true;` en el rpc, o `[deprecated = true]` en un campo, con comentarios `// x-deprecated-since:`, `// x-retirement-date:` y `// x-replaced-by:` que llevan los mismos datos. El elemento se quita cuando se cumple su fecha de retiro, y antes se revisan sus consumidores (RegistroConsumidores).
- **Una versión que convive es otra API.** Una versión nueva que se elabora aparte y sigue vigente junto a la anterior toma su propio identificador API-NN y declara `x-evolves-from` con el identificador de la original. Una versión que reemplaza a la vigente conserva el identificador. Una versión en elaboración declara su estado y nunca se publica como vigente.
- **Contrato generado desde el código.** Cuando la especificación se genera a partir del código, el código es la fuente: los bloques se redactan en las anotaciones o comentarios que lee el generador, y la especificación generada se valida igual.

## Ejemplo

Abreviado, en OpenAPI.

```yaml
openapi: 3.1.0
info:
  title: API de remitos
  description: Consulta de remitos emitidos, para los sistemas de logística de los clientes.
  version: 1.2.0
  x-artifact-id: API-03
paths:
  /remitos/{numero}:
    get:
      summary: Obtener un remito por su número
      description: Responde a RF-112. Solo devuelve remitos del cliente autenticado.
      security:
        - oauth2: [remitos.lectura]
      parameters:
        - name: numero
          in: path
          required: true
          schema: { type: string, pattern: '^R-[0-9]{8}$' }
      responses:
        '200':
          description: El remito.
          content:
            application/json:
              schema: { $ref: '#/components/schemas/Remito' }
              examples:
                emitido:
                  value: { numero: R-00012345, fecha: '2026-11-30', estado: emitido }
        '404':
          description: No existe un remito con ese número para el cliente. Quien consume no reintenta.
components:
  schemas:
    Remito:
      type: object
      required: [numero, fecha, estado]
      properties:
        numero: { type: string }
        fecha: { type: string, format: date }
        estado: { type: string, enum: [emitido, entregado, anulado] }
  securitySchemes:
    oauth2:
      type: oauth2
      flows:
        clientCredentials:
          tokenUrl: https://auth.example.com/token
          scopes: { remitos.lectura: Leer remitos }
```

## Referencias

- OpenAPI Initiative, *OpenAPI Specification*: <https://spec.openapis.org/oas/latest.html>
- *AsyncAPI Specification*: <https://www.asyncapi.com/docs/reference/specification/latest>
- Google, *Protocol Buffers*: <https://protobuf.dev/>
- Redocly CLI: <https://redocly.com/docs/cli/>; Spectral: <https://github.com/stoplightio/spectral>; oasdiff: <https://github.com/oasdiff/oasdiff>; buf: <https://buf.build/docs/>
