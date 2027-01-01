<!-- source: artifacts/ImplementationSpecification.md | source-hash: sha256:02c0c21402cbe64680071138bae2595445ce2033082a6a723182295903964ccf -->
# EspecificaciónImplementación

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | Especificación |
| **Composición** | Compuesta: reúne los artefactos que especifican un componente, con bloques propios |
| **Necesidad** | Consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Diseño |
| **Roles que lo requieren** | Construcción, QA |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Declarativa |
| **Obligatoriedad** | Opcional: quien codifica un componente necesita reunir lo que dicen de él varios artefactos |
| **Alcance** | Sistema, por componente |
| **Ciclo de vida** | Acumulativo, con versiones. Cada unidad de trabajo actualiza su cobertura. |
| **Soporte** | Markdown con referencias por identificador a los artefactos que reúne, un archivo por componente en la carpeta del componente, con el nombre `implementation-spec.md` salvo que el proyecto fije otro |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado; el bloque Cobertura se genera a partir del análisis de lo que hay |

## Descripción

La EspecificaciónImplementación reúne todo lo que necesita quien codifica un componente, sea una persona o un agente. Se aplica a cualquier componente: un servicio, un componente interno, una interfaz de usuario, un agente.

Se construye en tres pasos:

1. **Definir el artefacto objetivo.** Los bloques y los artefactos que reúne están definidos en esta ficha.
2. **Analizar lo que hay.** Para cada bloque y cada artefacto reunido, se determina si ya está resuelto o si falta.
3. **Identificar las fuentes.** Para cada faltante, esta ficha y la ficha del artefacto que falta indican de qué fuentes sale.

El componente se codifica a partir de la especificación completa. Un agente puede proponer código con faltantes, siempre que los informe.

## Análisis de lo que hay

El resultado del análisis depende del punto de partida:

| Punto de partida | Resuelto | Faltante |
|---|---|---|
| Hay código generado | Lo que cubre el generador y verifican sus pruebas generadas | Los espacios que el generador reserva para completar |
| Hay un contrato | Los contratos que el componente expone | Todo lo que el contrato deja abierto: lo que el componente hace por dentro |
| No hay nada | Ningún bloque | Todos los bloques y artefactos obligatorios |

Una parte generada cuenta como resuelta cuando sus pruebas generadas la verifican.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Identificación** | Nombre del componente, sistema al que pertenece y tipo de componente. | Descriptiva | Informativa | Tabla | Obligatorio |
| **Propósito** | Qué hace el componente y qué necesidad resuelve dentro del sistema. | Expositiva | Informativa | Texto | Obligatorio |
| **Cobertura** | El estado de cada bloque y de cada artefacto reunido: resuelto, con su origen (generado, existente), o faltante, con sus fuentes. | Descriptiva | Informativa | Tabla | Obligatorio |

## Artefactos que reúne

Cada artefacto se reúne por su identificador, en su versión vigente.

| Artefacto | Qué aporta | Obligatoriedad |
|---|---|---|
| **API** que expone | Las operaciones, mensajes y errores que el componente ofrece | Condicional: el componente expone una interfaz |
| **API** que consume | Lo que el componente usa de otros sistemas o componentes | Condicional: el componente consume otras interfaces |
| **RequisitoFuncional** | Lo que el componente debe hacer, con criterios de aceptación | Obligatorio |
| **RequisitoNoFuncional** | Las condiciones de calidad que el componente cumple | Obligatorio |
| **Dominio** | Los conceptos que el componente maneja | Obligatorio |
| **Datos** | Lo que el componente persiste | Condicional: el componente persiste información |
| **Estado** | Los estados de las entidades que el componente hace cambiar | Condicional: entidades con estados relevantes |
| **LógicaDecisión** | Las reglas que el componente aplica | Condicional: decisiones que dependen de condiciones |
| **Actividades** y **Secuencia** | El orden en que el componente realiza un caso de uso y con quién interactúa | Condicional: casos de uso con varios pasos o participantes |
| **UI** | La interfaz de usuario | Condicional: el componente tiene interfaz de usuario |
| **DecisiónArquitectura** | Las decisiones vigentes que restringen al componente | Obligatorio |
| **ModeloAmenazas** | Las amenazas y controles que aplican al componente | Condicional: el componente maneja datos sensibles o está expuesto |
| **GuíaBuenasPrácticas** | Las prácticas de la tecnología del componente | Obligatorio |
| **GuíaEjecuciónCasos** | Cómo se verifica el componente | Obligatorio |
| **Ejemplo** | Componentes similares bien resueltos | Condicional: trabajan agentes |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Identificación** | DecisiónArquitectura; Despliegue (modelo) | El componente se identifica con el mismo nombre que en la arquitectura. |
| **Propósito** | RequisitoFuncional; DecisiónArquitectura | Expresa en un párrafo qué hace el componente, de modo que se distingue de los demás componentes del sistema. |
| **Cobertura** | El análisis de lo que hay: registro del generador, contratos, artefactos existentes | Cada bloque y cada artefacto obligatorio tiene un estado; cada faltante indica sus fuentes. |

Cada artefacto reunido cumple los criterios de aceptación de su propia ficha y está vigente.

## Reglas propias

- Una EspecificaciónImplementación por componente.
- Los artefactos reunidos se referencian por identificador; su contenido vive en el artefacto de origen.
- Cada faltante del bloque Cobertura lo resuelve el rol que aporta el artefacto que falta; las tareas de construcción que lo necesitan esperan a que se resuelva. Un faltante encontrado al codificar le llega a ese rol como una [Señal](Signal.md).
- El archivo TODO.md del componente, cuando el proyecto lo usa, es una vista generada del trabajo abierto del componente, no una lista propia. El README del componente describe lo que el componente es.
- El componente se construye en tareas de construcción que cubren cada criterio de aceptación, regla y operación de la especificación ([Artefactos del desarrollo de software](../domains/software-development.md), sección 3, Cómo se construye un componente).

## Ejemplo

> **Identificación**
>
> | Componente | Sistema | Tipo |
> |---|---|---|
> | Servicio de facturas | Facturación | Servicio |
>
> **Propósito:** Emite las facturas de las ventas confirmadas y publica cada factura emitida para Cobranzas.
>
> **Cobertura**
>
> | Bloque o artefacto | Estado | Origen o fuentes |
> |---|---|---|
> | API que expone (API-14) | Resuelto | Generado: rutas, errores, seguridad, persistencia y mapeos, verificados por las pruebas generadas |
> | API que consume: evento de factura emitida (API-21) | Resuelto | Generado |
> | RequisitoFuncional RF-112 | Resuelto | Existente |
> | LógicaDecisión del cálculo de impuestos | Faltante | Análisis: normativa impositiva vigente |
> | Estado de la factura | Faltante | Análisis y Diseño: RequisitoFuncional RF-112, DecisiónArquitectura DA-12 |
> | Lógica del servicio para la emisión | Faltante | Espacio reservado por el generador; se especifica con LógicaDecisión y Estado |
> | DecisiónArquitectura DA-12 | Resuelto | Existente |

## Referencias

- Cyrille Martraire, *Living Documentation: Continuous Knowledge Sharing by Design*, Addison-Wesley, 2019.
