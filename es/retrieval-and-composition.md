<!-- source: retrieval-and-composition.md | source-hash: sha256:99fbc1c96770a60d2e6b9873f9b705740135ba6a926c479c74646c4758d73643 -->
# Recuperación y composición de artefactos

Este documento desarrolla los principios de recuperación de [Knowledge Assembly](knowledge-assembly.md) (sección 7). Describe cómo los artefactos alimentan una base de recuperación, cómo se consulta esa base y cómo la recuperación compone artefactos a pedido. Las consultas se ofrecen a personas y agentes mediante un servidor MCP (*Model Context Protocol*).

La recuperación sigue el enfoque de generación aumentada por recuperación (RAG, *retrieval-augmented generation*; Lewis et al., 2020): el contenido que recibe un agente proviene de los artefactos y no de lo que el modelo trae consigo.

---

## 1. Unidad de recuperación

La unidad de recuperación es el **bloque**. Cada bloque tiene una sola configuración y una sola función, y por eso cada unidad indexada representa una sola cosa.

El tamaño de los bloques varía, y la indexación lo ajusta con tres reglas:

- **Bloques breves.** Los bloques que identifican o califican al artefacto, como el título o el estado, se incorporan como metadatos de los demás bloques del artefacto.
- **Formatos con estructura propia.** Cada formato tiene un adaptador que divide el artefacto en bloques según la correspondencia que establece la ficha de su tipo.
- **Bloques extensos.** Un bloque extenso se divide según la estructura de su propio soporte: un contrato de interfaz por operación, un proceso por subproceso, una tabla de decisión por regla o grupo de reglas. Cada parte conserva la identificación del bloque del que proviene.

---

## 2. Contexto de cada bloque

Cada bloque se indexa junto con una línea de contexto que identifica el sistema, el artefacto y el bloque. Así, un bloque recuperado aislado conserva el sentido que tiene dentro de su artefacto. Es la técnica que Anthropic describe como *Contextual Retrieval* (2024).

---

## 3. Metadatos

Cada bloque indexado lleva como metadatos las clasificaciones del marco:

| Metadato | Origen en el marco |
|---|---|
| Identificador del bloque y del artefacto | Identificación estable, la misma que usan las referencias de reemplazo |
| Sistema | El sistema sobre el que trata el artefacto |
| Tipo de artefacto | Tipo por propósito y tipo concreto (sección 2 del marco) |
| Necesidad | La necesidad del receptor que cubre el artefacto (sección 2) |
| Configuración textual | La del bloque (sección 3) |
| Técnica | La del bloque (sección 3) |
| Función textual | La del bloque (sección 4) |
| Rol de origen | El rol que origina el artefacto, con su autoridad (sección 5) |
| Alcance y ciclo de vida | Los del artefacto (sección 6) |
| Vigencia | Estado, desde cuándo es obsoleto, fecha de retiro, reemplazo y nota (sección 6) |
| Soporte fuente | El soporte del que proviene el bloque y su ubicación |

Los metadatos permiten filtrar antes de comparar por similitud. Los filtros más útiles responden a las necesidades del marco:

- **Para actuar** (resolver una tarea, consultar): bloques vigentes.
- **Para entender o conocer lo sucedido:** bloques vigentes, obsoletos y retirados, ordenados en el tiempo.
- **Para conocer los límites:** bloques con función apelativa, obligativa o declarativa, con el rol que les da autoridad.
- **Para verificar el resultado:** bloques de verificación asociados a la tarea.

---

## 4. Soportes no textuales

Un diagrama, una tabla de decisión o un esquema se indexan a partir de un **soporte derivado textual**: una descripción generada a partir de la fuente, que expresa su contenido en lenguaje natural. El resultado de la búsqueda remite a la fuente, que es la que recibe quien consulta. La descripción se regenera cada vez que cambia la fuente.

---

## 5. Grafo de relaciones

Las relaciones del marco se registran como un grafo, que se recorre además de buscarse por similitud:

| Relación | Entre |
|---|---|
| Compone | Un artefacto compuesto y los artefactos que reúne; un artefacto y sus bloques |
| Reemplaza | Un artefacto obsoleto y su reemplazo |
| Evoluciona de | Un artefacto que convive con el original del que se elaboró, con identificador propio |
| Origina | Un rol y los artefactos que provee |
| Requiere | Un rol y los artefactos que requiere |
| Especializa | Un tipo concreto y su tipo general |
| Ejemplifica | Un Ejemplo y el artefacto que ejemplifica |
| Deriva | Un soporte derivado y su soporte fuente |
| Surge de | Una Cuestión y la cuestión de la que surge |
| Depende de | Una Cuestión y las cuestiones cuya decisión necesita |
| Consume | Un componente y cada interfaz que requiere de otro sistema (API, RecursoCompartido o paquete), con las operaciones o los recursos que usa; se toma del RegistroConsumidores |

Una consulta como "qué reemplaza a este artefacto", "qué requiere este rol" o "quién consume esta interfaz" se resuelve recorriendo el grafo. El análisis de impacto usa la relación Consume: la similitud no da vínculos exactos, y un consumidor que falta deja el análisis incompleto. Una consulta abierta se resuelve combinando la búsqueda por similitud, los filtros por metadatos y la expansión por el grafo: a partir de los bloques más similares, se agregan los que se relacionan con ellos. El enfoque que combina grafo y recuperación tiene como antecedente GraphRAG (Edge et al., Microsoft, 2024).

---

## 6. Vigencia del índice

El índice es un soporte derivado de los artefactos y se mantiene sincronizado con ellos. Se actualiza ante estos eventos:

- **Cambio de contenido** de un artefacto: se reindexan sus bloques.
- **Cambio de estado** de vigencia: se actualizan los metadatos de sus bloques.
- **Integración** de una unidad de trabajo en un artefacto de sistema: los bloques integrados se indexan en el artefacto de sistema, y los de la unidad de trabajo quedan como obsoletos, con el artefacto de sistema como reemplazo.
- **Obsolescencia detectada:** los bloques se marcan con la fecha de detección.
- **Obsolescencia de una parte** de un artefacto que consumen otros sistemas: el elemento se marca con sus datos de obsolescencia, y el análisis de impacto lista lo relacionado para revisarlo.
- **Versión propuesta:** se indexa aparte de la vigente y con su estado, para que el contexto para actuar nunca la incluya como vigente. El contexto para actuar en la rama de trabajo que la prepara la incluye rotulada como propuesta (sección 6 del marco, Vigencia y ramas).

Las reglas de consistencia de la vigencia (sección 6 del marco) se aplican también al índice.

---

## 7. Composición de artefactos

La recuperación arma artefactos a pedido. Cada tipo de artefacto tiene definida su estructura de bloques en su archivo de la carpeta `artefactos/`: qué bloques tiene, con qué configuración, función y técnica, y cuáles son obligatorios. A partir de esa estructura, la composición recupera para cada bloque el contenido que corresponde y arma el artefacto.

Por ejemplo, ante una alerta, la composición arma una GuíaOperación con el disparador, el procedimiento, la decisión de escalamiento y la verificación que corresponden a esa alerta, a partir de los bloques indexados de distintos artefactos.

Un artefacto compuesto a pedido sigue estas reglas:

- **Es un soporte derivado.** Cada bloque remite a su fuente. Cuando se conserva, se conserva como derivado y se regenera cuando cambian sus fuentes.
- **Su vigencia es la de sus bloques.** El artefacto compuesto es vigente cuando todos sus bloques lo son. Un bloque obsoleto se presenta con su nota y su reemplazo.
- **Cada bloque conserva su autoridad.** Un bloque declarativo mantiene el rol que lo originó, y quien recibe el artefacto sabe qué restricción viene de qué rol.
- **Los bloques faltantes se informan.** Cuando un bloque obligatorio de la estructura no tiene contenido en la base, el artefacto compuesto lo señala como faltante. El contenido que genera un agente para completarlo es una propuesta, que adquiere autoridad cuando una persona con autoridad sobre ese rol la aprueba (sección 5 del marco).

La composición cumple, para cada tarea, la función que el CatálogoArtefactos cumple para el conjunto: le entrega a quien consulta solo lo que necesita.

---

## 8. Consultas del servidor MCP

El servidor MCP ofrece consultas expresadas en los términos del marco, para que quien consulta pida lo que necesita y reciba bloques con sus metadatos:

| Consulta | Qué devuelve |
|---|---|
| Buscar por necesidad | Bloques que cubren una necesidad sobre un tema, filtrados según esa necesidad |
| Obtener los límites | Bloques apelativos, obligativos y declarativos vigentes que afectan a un elemento, con su rol de origen |
| Componer un artefacto | Un artefacto de un tipo dado, armado a partir de los bloques que corresponden, con los faltantes señalados |
| Seguir el reemplazo | El reemplazo vigente de un artefacto obsoleto, recorriendo la cadena de reemplazos |
| Consultar la historia | Los bloques de un tema en orden temporal, incluidos los obsoletos y retirados |
| Recorrer relaciones | Los artefactos relacionados con uno dado, por tipo de relación |
| Consultar el catálogo | Los artefactos existentes, con su tipo, su vigencia y la tarea para la que conviene leer cada uno |

Cada resultado incluye la vigencia de cada bloque, para que un agente distinga lo que puede usar para actuar de lo que puede leer como historia.

---

## Referencias

- Patrick Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", *NeurIPS*, 2020.
- Anthropic, *Introducing Contextual Retrieval*, 2024: <https://www.anthropic.com/news/contextual-retrieval>
- Darren Edge et al., "From Local to Global: A Graph RAG Approach to Query-Focused Summarization", Microsoft Research, 2024.
- *Model Context Protocol*: <https://modelcontextprotocol.io/>
