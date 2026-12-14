<!-- source: artifacts/ConsumerRegistry.md | source-hash: sha256:8c1f338181dc5717f5eedc7ec4fc285f181b42e46633cefb358718edd60699ed -->
# RegistroConsumidores

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | Registro |
| **Composición** | Simple |
| **Necesidad** | Consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Arquitectura |
| **Roles que lo requieren** | Arquitectura, Diseño, Construcción, QA |
| **Configuración predominante** | *Descriptiva* |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Condicional: hay integraciones entre sistemas |
| **Alcance** | Sistema: cada archivo describe un componente, y el registro reúne los componentes de todos los sistemas de la organización |
| **Ciclo de vida** | Acumulativo. Cada integración nueva agrega una entrada; una integración que se retira se quita, y el historial queda en el control de versiones. |
| **Soporte** | Con herramienta de modelado, el modelo: componentes con interfaces requeridas vinculadas a las interfaces provistas, y valores etiquetados para lo que se usa. Sin herramienta de modelado, Markdown con encabezado YAML en un repositorio compartido de Arquitectura, un archivo por componente en la carpeta `components/` |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado por Arquitectura, o generado desde el modelo y desde los manifiestos de paquetes |

## Descripción

El RegistroConsumidores dice qué componente consume qué interfaz de otro sistema, y qué operaciones o recursos usa de ella. Es lo que un contrato no dice: una especificación OpenAPI describe lo que se ofrece, no a quienes lo consumen. El análisis de impacto, que se pide ante un cambio, recorre el código hasta la interfaz afectada y consulta este registro para encontrar a sus consumidores.

Lo provee Arquitectura. Cuando en el contexto de trabajo surge una integración entre sistemas, Arquitectura interviene y registra el vínculo. En un modelo, ese vínculo es la interfaz requerida del componente consumidor, asignada a la interfaz que provee el productor. En texto, el vínculo es una referencia por identificadores estables, que un script valida.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Componente** | El identificador estable del componente (CMP-NN), su nombre, el sistema al que pertenece y el repositorio donde está su código y sus artefactos. | Descriptiva | Informativa | Encabezado YAML | Obligatorio |
| **Interfaces requeridas** | Cada interfaz que el componente consume: el productor (CMP-NN), el identificador de la interfaz en el productor (API, RecursoCompartido o paquete con su versión), las operaciones o recursos que usa, el origen de la entrada y su fecha. | Descriptiva | Informativa | Lista en el encabezado YAML | Condicional: el componente consume interfaces de otros sistemas |
| **Notas** | Lo que la lista no alcanza a decir: una restricción del uso, una migración en curso. | Expositiva | Informativa | Texto | Opcional |

## Correspondencia con formatos

| Bloque | Modelo (por ejemplo, Enterprise Architect) | Markdown con encabezado YAML |
|---|---|---|
| **Componente** | Elemento componente, con su GUID | Campos `id`, `name`, `system` y `repository` |
| **Interfaces requeridas** | Interfaz requerida del componente, vinculada a la interfaz provista; valor etiquetado con las operaciones o recursos usados | Lista `requires`; cada elemento con `producer`, `interface`, `uses`, `origin` (`registered`, `model` o `manifest`) y `date` |
| **Notas** | Notas del componente o del vínculo | Cuerpo del archivo |

Una interfaz se identifica por el par productor e identificador (`CMP-02` y `RC-03`), porque los identificadores de los artefactos son únicos dentro de cada proyecto, no entre proyectos.

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Componente** | DecisiónArquitectura; Despliegue (modelo) | El identificador es único en el registro y el repositorio existe. |
| **Interfaces requeridas** | API; RecursoCompartido; conversación entre los roles cuando surge la integración | Cada referencia apunta a un componente del registro y a un identificador que existe en el repositorio de ese productor; las operaciones o recursos usados existen en esa interfaz. |
| **Notas** | Conversación entre los roles | Cada nota se refiere a una interfaz de la lista. |

## Reglas propias

- **Referenciar por identificador estable, nunca por nombre.** Los nombres de sistemas, interfaces y recursos cambian; los identificadores, no. El nombre acompaña al identificador solo para que se lea.
- **Un archivo por componente.** Cada componente tiene su archivo `components/CMP-NN-nombre.md`, con sus interfaces requeridas, igual que en el modelo el componente es dueño de sus interfaces requeridas. Un productor que no consume nada tiene su archivo igual, con la lista vacía: así se lo puede referenciar.
- **Validar en cada cambio.** Un script recorre `components/` y comprueba que cada referencia exista, en el registro y en el repositorio del productor. Una referencia rota es un error.
- **Validar con la Skill consumer-registry.** Su script `consumer_registry.py` valida el registro en texto (`check`) y lista los consumidores de una interfaz (`consumers`).
- **El consumidor se entera de lo que se vuelve obsoleto.** El chequeo compara lo que usa cada consumidor con lo vigente del productor, y avisa cada operación o recurso que usa y que el productor marcó obsoleto, con desde cuándo, su fecha de retiro y su reemplazo; de una entrada que no lista lo que usa avisa todas las partes obsoletas de la interfaz. Cada aviso dispara la revisión de lo relacionado (Knowledge Assembly, sección 6).
- **El modelo manda cuando existe.** Si la organización modela, la vista en texto se genera desde el modelo y no se edita a mano.

## Ejemplo

`components/CMP-07-contabilidad.md`:

```markdown
---
id: CMP-07
name: Contabilidad
system: Finanzas
repository: https://git.ejemplo.com/finanzas/contabilidad
requires:
  - producer: CMP-02
    interface: RC-03
    uses: [pagos, rechazos]
    origin: registered
    date: 2026-12-07
  - producer: CMP-04
    interface: API-14
    uses: [getInvoice, listInvoicesByDate]
    origin: registered
    date: 2026-11-20
  - producer: CMP-09
    interface: com.ejemplo:monedas@2.3
    uses: []
    origin: manifest
    date: 2026-12-01
---

La lectura de `rechazos` (CMP-02, RC-03) reemplaza desde 2026-12 la consulta manual al banco.
```

`components/CMP-02-cobranzas.md`:

```markdown
---
id: CMP-02
name: Cobranzas
system: Finanzas
repository: https://git.ejemplo.com/finanzas/cobranzas
requires: []
---
```

## Referencias

- OMG, *Unified Modeling Language (UML)*: interfaces provistas y requeridas de los componentes: <https://www.omg.org/spec/UML/>
