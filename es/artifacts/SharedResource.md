<!-- source: artifacts/SharedResource.md | source-hash: sha256:c8e69d5b2a9b93361584be91b7c3389989a19301739612fc70e09f45b84fc77c -->
# RecursoCompartido

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | GuíaReferencia |
| **Composición** | Simple |
| **Necesidad** | Consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Diseño, del sistema que produce los recursos |
| **Roles que lo requieren** | Arquitectura, Construcción, QA, Seguridad |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Obligativa |
| **Obligatoriedad** | Condicional: el sistema comparte con otros sistemas un recurso que no tiene un contrato de interfaz, como un archivo, una tabla o un elemento que otros copian |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. Cada cambio que rompe a los consumidores queda en el RegistroCambios. |
| **Soporte** | Markdown con encabezado YAML, un archivo por RecursoCompartido en la carpeta `shared-resources/` del proyecto productor, con el nombre `RC-NN-propósito.md` |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado |

## Descripción

El RecursoCompartido describe los recursos que un sistema produce y otros consumen sin un contrato de interfaz que los especifique: archivos que se intercambian, tablas compartidas en una base de datos o elementos que otro proyecto copia, como un catálogo. Agrupa los recursos que se comparten con un mismo propósito, igual que una API agrupa operaciones relacionadas. Es el compromiso del productor sobre esos recursos, igual que la API lo es sobre una interfaz.

Los consumidores no figuran en el artefacto: están en el RegistroConsumidores, donde Arquitectura registra qué componente consume qué recursos y qué parte de cada uno usa. El productor consulta ese registro para conocer a sus consumidores, y el análisis de impacto que se pide ante un cambio recorre el código hasta los recursos y consulta el mismo registro.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Descripción general** | El propósito que reúne a los recursos y para qué los usan los consumidores. | Expositiva | Informativa | Texto | Obligatorio |
| **Recursos** | Cada recurso con su nombre, su clase (archivo, tabla, elemento copiado u otra) y su ubicación: ruta, base de datos y tabla, o repositorio y elemento. | Descriptiva | Informativa | Encabezado YAML | Obligatorio |
| **Productor** | El sistema que escribe los recursos o que mantiene los originales. | Descriptiva | Declarativa | Encabezado YAML | Obligatorio |
| **Esquema o formato** | La estructura de cada recurso: campos, tipos y valores válidos. Cuando otro artefacto ya la define, como el modelo de Datos, el bloque lo referencia. | Descriptiva | Obligativa | Tabla; referencia por identificador; esquema JSON Schema o similar | Obligatorio |
| **Reglas de intercambio** | Momento y frecuencia del intercambio, quién crea y quién borra, codificación y bloqueos. | Descriptiva | Apelativa | Lista | Condicional: el intercambio tiene condiciones que los consumidores respetan |
| **Compatibilidad** | Los cambios que mantienen la compatibilidad con los consumidores y los que la rompen, comunes a todos los recursos o propios de uno. | Descriptiva | Obligativa | Tabla | Obligatorio |
| **Sincronización** | Cómo se lleva a la copia un cambio del original y quién lo hace. | Instructivo | Apelativa | Texto paso a paso | Condicional: algún recurso es un elemento copiado |

## Correspondencia con formatos

El encabezado YAML lleva los datos que se cruzan con el registro de consumidores. El resto de los bloques son secciones del cuerpo.

| Bloque | Markdown con encabezado YAML |
|---|---|
| **Identificador** | Campo `id`, con el prefijo RC (por ejemplo, RC-03); es también el comienzo del nombre del archivo (`RC-03-archivos-diarios-de-cobranzas.md`) |
| **Descripción general** | Campo `title` y sección `## Descripción general` |
| **Recursos** | Lista `resources`; cada elemento con los campos `name`, `kind` (`file`, `table`, `copy` u otro) y `location` |
| **Productor** | Campo `producer` |
| **Esquema o formato** | Sección `## Esquema o formato`, con una subsección por recurso |
| **Reglas de intercambio** | Sección `## Reglas de intercambio` |
| **Compatibilidad** | Sección `## Compatibilidad` |
| **Sincronización** | Sección `## Sincronización` |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Descripción general** | Conversación con los consumidores; RequisitoFuncional | Quien no conoce los recursos entiende para qué se comparten, y todos los recursos responden a ese propósito. |
| **Recursos** | DecisiónArquitectura; conversación con Construcción | La ubicación de cada recurso alcanza para encontrarlo sin preguntar. |
| **Productor** | DecisiónArquitectura | Nombra un solo sistema. |
| **Esquema o formato** | Dominio; bloque Recursos | Cada recurso tiene su esquema; cada campo tiene tipo y valores válidos, o el bloque referencia el artefacto que los define. |
| **Reglas de intercambio** | Conversación con los consumidores | Un consumidor nuevo sabe cuándo leer cada recurso y qué puede hacer con él. |
| **Compatibilidad** | Bloque Esquema o formato; conversación con los consumidores | Ante un cambio concreto, se puede decidir si rompe a los consumidores. |
| **Sincronización** | Bloque Recursos | Quien mantiene la copia puede actualizarla siguiendo los pasos. |

## Reglas propias

- **Un propósito, un artefacto.** Cada RecursoCompartido agrupa los recursos que el productor comparte con un mismo propósito, igual que una especificación OpenAPI agrupa operaciones relacionadas. Un sistema tiene tantos RecursoCompartido como propósitos (por ejemplo, uno para remitos y otro para facturas). Un recurso figura en un solo RecursoCompartido, y el artefacto tiene un solo productor.
- **Un archivo por RecursoCompartido.** Cada uno vive en su propio archivo dentro de `shared-resources/`, con el nombre `RC-NN-propósito.md`: el identificador y el propósito en minúsculas, separado por guiones. El identificador es único en el proyecto.
- **El productor redacta; Arquitectura registra a los consumidores.** El artefacto lo mantiene el productor. Cuando surge una integración, Arquitectura registra al consumidor en el RegistroConsumidores, con el identificador del RecursoCompartido y los recursos que usa.
- **Referenciar el esquema que ya existe.** Cuando el modelo de Datos u otro artefacto define la estructura, el bloque Esquema o formato lo referencia por identificador.
- **Los recursos con contrato usan su artefacto.** Lo que se intercambia por una interfaz especificada en OpenAPI, AsyncAPI, Protocol Buffers o WSDL se describe en la API.
- **Un recurso se retira pasando por la obsolescencia.** Un recurso o un campo que se va a dar de baja se marca antes como obsoleto en su entrada, con desde cuándo, su fecha de retiro, su reemplazo o la declaración de que no lo tiene, y una nota para el consumidor (Knowledge Assembly, sección 6): en la lista `resources`, los campos `deprecated: true`, `deprecated-since`, `retirement-date` y `replaced-by` (`none` cuando no lo tiene); se quita cuando se cumple su fecha de retiro, y antes se revisan sus consumidores (RegistroConsumidores). Una versión que convive con la anterior es otro RecursoCompartido, con identificador propio y `evolves-from` hacia el original.

## Ejemplo

```markdown
---
id: RC-03
title: Archivos diarios de cobranzas
producer: Cobranzas
resources:
  - name: pagos
    kind: file
    location: sftp://intercambio/cobranzas/pagos/AAAAMMDD.csv
  - name: rechazos
    kind: file
    location: sftp://intercambio/cobranzas/rechazos/AAAAMMDD.csv
---

## Descripción general

Cobranzas deja cada día los movimientos del día anterior para que Contabilidad registre los asientos: los pagos recibidos y los pagos rechazados por el banco.

## Esquema o formato

Ambos archivos son CSV con encabezado, separados por punto y coma y codificados en UTF-8.

### pagos

| Campo | Tipo | Valores válidos |
|---|---|---|
| fecha_pago | Fecha | AAAA-MM-DD |
| numero_factura | Texto | Identificador de factura (Datos, DAT-04) |
| importe | Decimal | Mayor que cero, dos decimales |
| medio | Texto | TRANSFERENCIA, TARJETA, EFECTIVO |

### rechazos

| Campo | Tipo | Valores válidos |
|---|---|---|
| fecha_rechazo | Fecha | AAAA-MM-DD |
| numero_factura | Texto | Identificador de factura (Datos, DAT-04) |
| motivo | Texto | Código de rechazo del banco |

## Reglas de intercambio

- Cobranzas publica los dos archivos antes de las 06:00.
- Los consumidores leen los archivos y no los modifican ni los borran.
- Cobranzas conserva cada archivo durante 90 días.

## Compatibilidad

| Cambio | Recurso | Efecto |
|---|---|---|
| Agregar un campo al final | Ambos | Compatible |
| Cambiar el separador, el orden o el nombre de un campo | Ambos | Rompe |
| Agregar un valor a `medio` | pagos | Rompe: los consumidores validan la lista |
```

En el RegistroConsumidores, Contabilidad (CMP-07) figura como consumidor de los dos recursos de RC-03.

## Referencias

- Gregor Hohpe y Bobby Woolf, *Enterprise Integration Patterns*, Addison-Wesley, 2003: patrones *File Transfer* y *Shared Database*.
