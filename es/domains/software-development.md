<!-- source: domains/software-development.md | source-hash: sha256:f1afa0dbaf67f6a7fa7917f48915ce7a041b473c8264659c1696de2cdac41caf -->
# Artefactos del desarrollo de software

Este documento aplica [Knowledge Assembly](../knowledge-assembly.md) al desarrollo de software. Define los roles del ciclo de desarrollo, los artefactos concretos que proveen y requieren, sus atributos y las técnicas propias del dominio. Los conceptos de receptor, propósito, configuración textual, función textual, bloque, técnica, rol y atributos son los del marco.

---

## 1. Roles del ciclo de desarrollo

Los roles y sus artefactos son un catálogo, y usarlos es opcional: por omisión, una persona y un agente trabajan con cuestiones, tareas y casos ejecutables, sin asignar roles (sección 3). Un rol se suma cuando un problema real pide su punto de vista. Lo que rige con o sin roles es que el agente propone y una persona decide.

El conjunto de roles toma como referencia los procesos técnicos de ISO/IEC/IEEE 12207 y las disciplinas de RUP. Cada rol puede ejercerlo una persona o un agente; cuando lo ejerce un agente, rige lo que establece el marco en su sección 5: el agente propone y una persona decide. La modificación de un sistema existente la realizan los mismos roles: Análisis define el cambio, Diseño lo resuelve, Construcción lo implementa y QA lo verifica.

| Rol | Foco |
|---|---|
| **Análisis** | La necesidad: qué debe resolver el sistema y con qué reglas. Valida, con apoyo de QA, que el sistema resuelva la necesidad real. |
| **Arquitectura** | La estructura del sistema, sus límites y su relación con otros sistemas. |
| **Diseño** | Cómo se resuelve cada parte del sistema por dentro. |
| **Construcción** | La implementación. |
| **QA** | El aseguramiento de la calidad (*quality assurance*): que el sistema cumpla lo especificado. |
| **Seguridad** | La gestión de las amenazas: su identificación, su evaluación y los controles que las mitigan. La protección de los datos. Lo que aporta llega al resto de los roles como requisitos no funcionales y restricciones: Análisis deriva los requisitos de seguridad a partir del ModeloAmenazas. |
| **Gestión de configuración y cambios** | Las versiones, las entregas y el control de los cambios. |
| **Despliegue** | La puesta en funcionamiento del sistema. |
| **Operación** | El funcionamiento diario del sistema: observarlo, responder ante fallas y cumplir los niveles de servicio comprometidos. Toma como referencia *Site Reliability Engineering* (Google) e ITIL 4. |

### Artefactos por rol

| Rol | Requiere | Provee |
|---|---|---|
| **Análisis** | GuíaDeUso, LógicaDecisión de fuentes externas, ModeloAmenazas, RegistroIncidentes, AnálisisIncidente | RequisitoFuncional, RequisitoNoFuncional, Actividades, Dominio, LógicaDecisión, Diccionario, Presentación, Pedido |
| **Arquitectura** | RequisitoFuncional, RequisitoNoFuncional, Dominio, ModeloAmenazas, ObjetivosServicio, DecisiónArquitectura, Despliegue (modelo), API, RecursoCompartido, RegistroConsumidores, Diccionario | DecisiónArquitectura, Despliegue (modelo), GuíaBuenasPrácticas, RegistroConsumidores |
| **Diseño** | RequisitoFuncional, Actividades, Dominio, LógicaDecisión, DecisiónArquitectura, RegistroConsumidores, Diccionario | Dominio, Estado, Datos, UI, API, RecursoCompartido, Secuencia, GuíaDeUso, EspecificaciónImplementación |
| **Construcción** | Estado, Datos, UI, API, RecursoCompartido, RegistroConsumidores, Secuencia, DecisiónArquitectura, GuíaBuenasPrácticas, GuíaEntornoEjecución, EspecificaciónImplementación, GuíaEjecuciónCasos, GuíaEntornoDesarrollo, Diccionario | Clase, GuíaEntornoDesarrollo, GuíaConfiguración |
| **QA** | RequisitoFuncional, RequisitoNoFuncional, LógicaDecisión, GuíaDeUso, API, RecursoCompartido, RegistroConsumidores, ObjetivosServicio, ModeloAmenazas, EspecificaciónImplementación, Diccionario | GuíaEjecuciónCasos |
| **Seguridad** | RequisitoNoFuncional, Datos, API, RecursoCompartido, DecisiónArquitectura, Despliegue (modelo), Diccionario | ModeloAmenazas |
| **Gestión de configuración y cambios** | DecisiónArquitectura, Diccionario | RegistroCambios, CatálogoArtefactos |
| **Despliegue** | Despliegue (modelo), GuíaConfiguración, RegistroCambios, Diccionario | GuíaConfiguración, GuíaEntornoEjecución |
| **Operación** | Despliegue (modelo), GuíaConfiguración, RequisitoNoFuncional, RegistroCambios, GuíaOperación, CatálogoMonitoreo, Diccionario | GuíaOperación, CatálogoMonitoreo, ObjetivosServicio, RegistroIncidentes, AnálisisIncidente |

Esta tabla es la fuente de las fichas de cada artefacto: el rol que lo provee, los roles que lo requieren y las fuentes de sus bloques se toman de ella. Un rol puede requerir artefactos que él mismo provee, cuando los usa para su trabajo.

La Especificación es un artefacto compuesto que reúne los requisitos y los modelos que proveen Análisis, Arquitectura y Diseño. La Explicación, el Tutorial y el Ejemplo los produce cualquier rol sobre su propio tema, y la Cuestión la abre cualquier rol sobre su propio tema. El InformeIncorporación lo provee el rol que incorpora los artefactos que provee (Knowledge Assembly, sección 5). La Skill la provee el rol cuya tarea resuelve; cuando produce un artefacto, el rol que provee ese artefacto. El Rol lo provee Gestión del marco al aplicar el marco al dominio, y describe la conducta de cada rol: sus preocupaciones, cuándo interviene, qué revisa y su autoridad. Gestión del marco es un rol de todo dominio que aplica el marco (Knowledge Assembly, sección 5).

Cualquier rol registra una Señal sobre un artefacto que provee otro rol, y la resuelve el rol que provee el artefacto (Knowledge Assembly, sección 5, Mejora). El proyecto declara sus roles y quién ejerce cada uno en `docs/roles.md`: una tabla con el rol, con el nombre que le da esta sección, y las personas que lo ejercen, separadas por comas. Las tareas y las señales nombran su rol con ese nombre y, cuando la organización asigna a alguien, una persona; las herramientas que listan el trabajo de un rol o de una persona leen ese archivo.

---

## 2. Artefactos

Cada artefacto concreto es un tipo de artefacto por propósito del marco. Los requisitos y los modelos de tipo GuíaReferencia forman parte de la Especificación. La configuración y la función son las predominantes entre los bloques del artefacto. La configuración en *cursiva* difiere de la habitual de su tipo general.

| Artefacto | Tipo general | Configuración predominante | Función predominante | Descripción |
|---|---|---|---|---|
| **RequisitoFuncional** | GuíaReferencia | Descriptiva | Declarativa | Requisito funcional. |
| **RequisitoNoFuncional** | GuíaReferencia | Descriptiva | Declarativa | Requisito no funcional. |
| **Actividades** | GuíaReferencia | *Narrativa* | Informativa | Modelo de actividades. |
| **Dominio** | GuíaReferencia | *Expositiva* | Informativa | Modelo de clases de dominio. Participa en Análisis y en Diseño. |
| **LógicaDecisión** | GuíaReferencia | Descriptiva | Declarativa o apelativa | Establece qué resultado corresponde para cada combinación de condiciones; toma el término *decision logic* de DMN (OMG). Su origen puede ser el propio sistema o una fuente externa, como una regulación, un estándar o el acuerdo con un proveedor. |
| **DecisiónArquitectura** | Explicación | Argumentativa | Declarativa | Registra una decisión de arquitectura: el contexto, la decisión tomada, su estado y sus consecuencias, según la estructura de los Architecture Decision Records (ADR) de Michael Nygard. Cambia solo mediante otra decisión del rol que tiene autoridad sobre ella. |
| **Estado** | GuíaReferencia | Descriptiva | Informativa | Modelo de estados. |
| **Datos** | GuíaReferencia | Descriptiva | Informativa | Modelo de datos, que se puede expresar como tablas o como clases. |
| **UI** | GuíaReferencia | Descriptiva | Informativa | Modelo de interfaz de usuario. |
| **API** | GuíaReferencia | Descriptiva | Obligativa | Especificación de la API. En Java puede ser un Javadoc. Sus variantes son **RestFul** y **SOAP**. |
| **RecursoCompartido** | GuíaReferencia | Descriptiva | Obligativa | Describe los recursos que el sistema comparte con otros sin contrato de interfaz (archivos, tablas o elementos que otro proyecto copia), agrupados por propósito. Lo redacta el productor; sus consumidores figuran en el RegistroConsumidores. Patrones de referencia: *File Transfer* y *Shared Database* (Hohpe y Woolf, 2003). |
| **Secuencia** | GuíaReferencia | *Narrativa* | Informativa | Modelo de secuencia. |
| **Clase** | GuíaReferencia | Descriptiva | Informativa | Modelo de clases de construcción. |
| **GuíaDeUso** | GuíaPráctica | Instructivo | Apelativa | La guía de uso del sistema. Se basa en los requisitos funcionales y en la interfaz de usuario. |
| **Presentación** | Explicación | Expositivo | Informativa | Le cuenta a una persona que no conoce el sistema qué problema resuelve, cómo se ve en uso, qué puede hacer con él, qué no hace y cómo empezar. Es el README del repositorio. |
| **GuíaEntornoDesarrollo** | GuíaPráctica | Instructivo | Apelativa | Una o varias guías para generar un entorno de desarrollo, local o remoto. Ejemplos: instalación del IDE, trabajo con GitLab. |
| **GuíaEntornoEjecución** | GuíaPráctica | Instructivo | Apelativa | Una o varias guías para generar un entorno de ejecución, local o remoto. Ejemplos: instalación de la base de datos, instalación de un software. Si se usan servicios u otros recursos, se complementa con una GuíaConfiguración. |
| **GuíaConfiguración** | GuíaPráctica | Instructivo | Apelativa | Establece los pasos para realizar la configuración. |
| **GuíaEjecuciónCasos** | GuíaPráctica | Instructivo | Apelativa | Establece cómo hacer las pruebas. Para un agente, acompaña cada tarea con los criterios que permiten comprobar su resultado. |
| **ModeloAmenazas** | GuíaReferencia | Descriptiva | Informativa | Describe los activos del sistema, las amenazas que los afectan y los controles que los protegen. Técnica de referencia: STRIDE (Kohnfelder y Garg, Microsoft, 1999). |
| **RegistroCambios** | Registro | Narrativa | Informativa | Relata en orden los cambios de cada versión del sistema, según la convención *Keep a Changelog*. |
| **Despliegue (modelo)** | GuíaReferencia | Descriptiva | Informativa | Modelo de despliegue. |
| **GuíaOperación** | GuíaPráctica | Instructivo | Apelativa | Conocido como *runbook*. Contiene los procedimientos de operación: arrancar y detener el sistema, responder a cada alerta, recuperarse de una falla, limpiar logs y temporales, renovar certificados SSL y realizar backups. |
| **CatálogoMonitoreo** | GuíaReferencia | Descriptiva | Informativa | Describe qué se observa del sistema: métricas, registros y alertas, con su significado y sus umbrales. |
| **ObjetivosServicio** | GuíaReferencia | Descriptiva | Obligativa | Establece los niveles de servicio comprometidos (SLO y SLA): disponibilidad, tiempo de respuesta, tiempo de recuperación. |
| **RegistroConsumidores** | Registro | *Descriptiva* | Informativa | Dice qué componente consume qué interfaz de otro sistema y qué operaciones o recursos usa. Lo provee Arquitectura cuando surge una integración entre sistemas. Con herramienta de modelado, es el modelo (interfaces requeridas vinculadas); sin ella, texto con identificadores estables que un script valida. |
| **RegistroIncidentes** | Registro | Narrativa | Informativa | Relata en orden cada incidente: detección, impacto y resolución. |
| **Cuestión** | Registro | Narrativa | Informativa | Registra un tema de trabajo como una pregunta abierta: su contexto, el estado en que quedó, las posiciones consideradas y la decisión. Las cuestiones forman un grafo en el que una cuestión surge de otra y espera la decisión de otras, según IBIS (Kunz y Rittel, 1970). Permite dejar un tema en espera y retomarlo sin la conversación que lo produjo. |
| **AnálisisIncidente** | Explicación | Argumentativa | Informativa | Conocido como *postmortem*. Explica por qué ocurrió un incidente y qué se cambia para evitarlo, con el enfoque sin culpables de *Site Reliability Engineering*. |
| **EspecificaciónImplementación** | Especificación | Descriptiva | Declarativa | Reúne todo lo que necesita quien codifica un componente: los contratos que expone y consume, los requisitos, el dominio, los datos, los estados, las reglas, las decisiones y la verificación. Su bloque Cobertura indica qué está resuelto y qué falta, con sus fuentes. Es un artefacto compuesto. |
| **Skill** | GuíaPráctica | Instructivo | Apelativa | Le indica a un agente cómo realizar una tarea o producir un tipo de artefacto: qué leer, qué pasos seguir, qué producir y cómo comprobar el resultado. Es un artefacto compuesto, según la especificación Agent Skills. |
| **Rol** | GuíaReferencia | Descriptiva | Apelativa | Describe un rol desde el punto de vista de quien lo ejerce: su foco, lo que vigila, las situaciones en las que interviene, lo que revisa de otros roles y su autoridad. Es la fuente de la skill del rol, que da al agente el punto de vista, mientras las skills de artefacto le dicen cómo producir cada uno. |
| **GuíaBuenasPrácticas** | GuíaPráctica | Instructivo | Apelativa | Cada tecnología tiene una guía práctica, que contiene las buenas prácticas como solución propuesta. |
| **Diccionario** | GuíaReferencia | Descriptiva | Informativa | Los términos del negocio que usa el sistema, con su significado en él: el lenguaje que comparten los roles y los agentes. |
| **CatálogoArtefactos** | CatálogoArtefactos | Descriptiva | Informativa | Dice qué artefactos tiene el sistema, dónde está cada uno, de qué tipo es, quién lo provee, si está vigente y, para los incorporados, su fuente original y su InformeIncorporación. Registra también las fuentes externas, con el hash que permite saber si cambiaron. |
| **InformeIncorporación** | Registro | Narrativa | Informativa | Registra una incorporación de artefactos que no se confeccionaron según el marco: lo revisado, la evaluación de cada artefacto contra su ficha, la decisión con su motivo y las confirmaciones de lo aprobado fuera del marco. |
| **Pedido** | Registro | Narrativa | Informativa | Registra lo que alguien pide, con los archivos que lo acompañan y sus transcripciones, y lo que salió de él. Es el origen que citan los requisitos y el disparador del trabajo: lo que llega a la bandeja y cada pedido recibido están pendientes (Knowledge Assembly, sección 5). |
| **Señal** | Registro | Narrativa | Informativa | Registra lo que un rol encuentra en un artefacto que provee otro rol (un faltante, una contradicción, un error), dirigido al rol que lo resuelve, con su tipo, artefacto, bloque y resolución. Se conserva después de resolverse, para contar las señales que se repiten (Knowledge Assembly, sección 5). |

Los modelos de análisis y diseño (actividades, clases, estados, secuencia, despliegue) usan la notación [UML](https://www.omg.org/spec/UML/) del OMG.

### Necesidades y propiedades transversales del agente en el desarrollo

Las necesidades y las propiedades transversales que el marco agrega para el agente se cubren en este dominio con artefactos concretos:

| Necesidad o propiedad | Artefactos |
|---|---|
| Consultar | CatálogoArtefactos, en forma de AGENTS.md o llms.txt |
| Conocer lo sucedido | RegistroCambios, RegistroIncidentes, Cuestión, InformeIncorporación, Pedido, Señal |
| Conocer los límites | DecisiónArquitectura, LógicaDecisión, RequisitoNoFuncional, ObjetivosServicio |
| Verificar el resultado | GuíaEjecuciónCasos, que para un agente acompaña cada tarea con los criterios que permiten comprobar su resultado |

La configuración de la skill artifact-index para este dominio es [`software-development.index.json`](../../domains/software-development.index.json): los prefijos de identificador, la ubicación de los artefactos de cada tipo, los valores de estado y las relaciones que el índice lee para responder el contexto de un elemento y el impacto de cambiarlo, y los campos de encabezado, estados y bloques obligatorios de cada tipo que valida su comando check, tomados de las fichas. Cada proyecto la extiende con sus rutas y su registro de consumidores.

### Bloques de cada artefacto

En el desarrollo de software, muchos artefactos tienen soportes con formato propio: especificaciones OpenAPI, AsyncAPI, Protocol Buffers y WSDL, colecciones de herramientas de prueba de interfaces como Postman o Bruno, descripciones de herramientas de servidores MCP, tarjetas de agentes A2A y skills de agentes. Otros se generan a partir de una fuente, como los esqueletos de componentes y las pruebas que se generan desde una especificación de interfaz. Para estos artefactos, la ficha establece la correspondencia entre sus bloques lógicos y los elementos de cada formato, como lo indica el marco en su sección 6.

Cada artefacto tiene un archivo propio, en la carpeta `artefactos/`, que describe sus bloques: qué contiene cada uno, su configuración, su función, su técnica y su obligatoriedad. La estructura de esos archivos está en [`artifacts/_template.md`](../artifacts/_template.md).

---

## 3. Atributos por artefacto

La obligatoriedad ubica cada artefacto en uno de los tres grupos del marco (sección 6, Obligatoriedad):

- **Por omisión:** la Cuestión, la GuíaEjecuciónCasos como casos ejecutables, y la tarea, que es la unidad de trabajo y no un artefacto.
- **Condicional:** el modelo de Estado, la LógicaDecisión, los contratos con otros sistemas, es decir, la API y el RecursoCompartido, y el ModeloAmenazas. El cambio los crea o los actualiza cuando cumple su condición.
- **Opcional:** los demás. El texto que sigue a la palabra dice dónde suele aparecer el problema que pide el artefacto; que se cumpla no alcanza: el problema tiene que haber ocurrido, o alguien tiene que pedir el artefacto.

| Artefacto | Obligatoriedad | Alcance | Ciclo de vida | Soporte |
|---|---|---|---|---|
| **RequisitoFuncional** | Opcional: el cambio agrega o modifica una capacidad | Unidad de trabajo | Se integra a la Especificación al entregarse. | Texto |
| **RequisitoNoFuncional** | Opcional: hay que cumplir y medir una condición de calidad | Sistema | Acumulativo. | Tabla |
| **Actividades** | Opcional: procesos con varios pasos o actores | Unidad de trabajo | Se integra a la GuíaReferencia al entregarse. | Diagrama de actividades o BPMN |
| **Dominio** | Opcional: los conceptos del negocio se confunden, o el código no muestra cómo se relacionan | Sistema | Acumulativo. | Diagrama de clases |
| **LógicaDecisión** | Condicional: el cambio toca un resultado que depende de una combinación de condiciones | Sistema | Acumulativo. Cada regla conserva su origen. | Tabla de decisión DMN; texto con pocas condiciones |
| **DecisiónArquitectura** | Opcional: una decisión de arquitectura se tiene que leer aparte de las cuestiones, por ejemplo por otros equipos | Evento | Por estados: propuesta, aceptada, obsoleta, reemplazada (Nygard). | Markdown con encabezado YAML y estructura ADR, un archivo por decisión en `architecture-decisions/` |
| **Estado** | Condicional: el cambio toca una entidad cuyo estado limita lo que se puede hacer con ella | Sistema | Acumulativo. | Diagrama de estados |
| **Datos** | Opcional: el sistema persiste información | Sistema | Acumulativo. | Diagrama de clases o entidad-relación; esquema de base de datos |
| **UI** | Opcional: el sistema tiene interfaz de usuario | Sistema | Acumulativo. | Prototipo o maqueta |
| **API** | Condicional: el cambio expone o modifica una interfaz que consumen otros sistemas | Sistema | Acumulativo. Cada versión queda en el RegistroCambios. | Especificación legible por máquina: OpenAPI, AsyncAPI, Protocol Buffers, WSDL |
| **RecursoCompartido** | Condicional: el cambio toca un recurso compartido con otros sistemas sin contrato de interfaz, como un archivo, una tabla o un elemento que otros copian | Sistema | Acumulativo. Cada cambio que rompe a los consumidores queda en el RegistroCambios. | Markdown con encabezado YAML, un archivo por RecursoCompartido en la carpeta `shared-resources/` |
| **Secuencia** | Opcional: interacciones entre varios participantes | Unidad de trabajo | Se integra a la GuíaReferencia al entregarse. | Diagrama de secuencia |
| **Clase** | Opcional: la estructura de un componente es difícil de seguir en su código | Sistema | Acumulativo. | Diagrama de clases |
| **GuíaDeUso** | Opcional: el sistema tiene usuarios finales | Sistema | Acumulativo. | Texto con imágenes |
| **Presentación** | Opcional: el sistema lo usan o lo adoptan personas que no lo construyeron | Sistema | Acumulativo. Se revisa con cada versión que agrega, cambia o quita una capacidad. | `README.md` en la raíz del repositorio |
| **GuíaEntornoDesarrollo** | Opcional: preparar el entorno de desarrollo lleva pasos que ningún script ni archivo del repositorio ejecuta | Sistema | Acumulativo. | Texto paso a paso; script ejecutable cuando el procedimiento es automatizable |
| **GuíaEntornoEjecución** | Opcional: crear el entorno de ejecución lleva pasos que ningún script ni archivo del repositorio ejecuta | Sistema | Acumulativo. | Texto paso a paso; script ejecutable cuando el procedimiento es automatizable |
| **GuíaConfiguración** | Opcional: el sistema requiere configuración | Sistema | Acumulativo. | Texto paso a paso; archivo de configuración comentado |
| **GuíaEjecuciónCasos** | Por omisión: todo cambio que modifica un comportamiento tiene al menos un caso ejecutable | Unidad de trabajo | Se integra a los casos de regresión del sistema al entregarse. | Pruebas ejecutables; texto para las pruebas manuales |
| **ModeloAmenazas** | Condicional: el cambio expone datos personales o sensibles por una entrada nueva o a un destinatario nuevo, o una norma exige un análisis de riesgos | Sistema | Acumulativo. Se revisa con cada cambio que modifica lo expuesto. | Diagrama de flujo de datos con tabla de amenazas |
| **RegistroCambios** | Opcional: otros usan las versiones del sistema y necesitan saber qué cambió | Evento | Por estados: cada versión agrega su entrada. | Texto en entradas fechadas |
| **Despliegue (modelo)** | Opcional: el sistema corre en varios nodos o entornos | Sistema | Acumulativo. | Diagrama de despliegue |
| **GuíaOperación** | Opcional: el sistema está en producción | Sistema | Acumulativo. | Texto paso a paso; diagrama de actividades con condiciones; script ejecutable |
| **CatálogoMonitoreo** | Opcional: el sistema está en producción | Sistema | Acumulativo. | Tabla |
| **ObjetivosServicio** | Opcional: hay niveles de servicio comprometidos | Sistema | Acumulativo. Cambia por un nuevo acuerdo. | Tabla |
| **RegistroConsumidores** | Opcional: hay integraciones entre sistemas | Sistema | Acumulativo. El historial queda en el control de versiones. | El modelo, cuando la organización modela; si no, Markdown con encabezado YAML en un repositorio compartido de Arquitectura, un archivo por componente |
| **RegistroIncidentes** | Opcional: el sistema está en producción | Evento | Por estados: abierto, resuelto, analizado. | Texto en entradas fechadas |
| **Cuestión** | Por omisión: un tema necesita una decisión, o queda abierto al terminar una sesión de trabajo | Unidad de trabajo | Por estados: abierta, en espera, propuesta, decidida, descartada. Su decisión se integra al artefacto que corresponda. | Markdown con encabezado YAML; mapa derivado en Mermaid |
| **AnálisisIncidente** | Opcional: incidentes con impacto significativo | Evento | Por estados: en análisis, cerrado. Sus acciones vuelven a Análisis como requisitos. | Texto con línea de tiempo |
| **Especificación** | Opcional: hay que entregar los requisitos y los modelos como un conjunto | Sistema | Acumulativo. Recibe los requisitos de cada funcionalidad entregada. | Compuesto por los soportes de los artefactos que contiene |
| **Diccionario** | Opcional: un término se entiende de distintas maneras | Sistema | Acumulativo. | Glosario en tabla |
| **GuíaBuenasPrácticas** | Opcional: el mismo problema se repite en el código y ningún control automático lo encuentra | Sistema | Acumulativo. | Texto con ejemplos |
| **CatálogoArtefactos** | Opcional: trabajan agentes | Sistema | Acumulativo. Se actualiza con cada artefacto nuevo, movido, incorporado o retirado. | Tabla; archivo legible por máquina, como AGENTS.md o llms.txt |
| **InformeIncorporación** | Opcional: se incorporan artefactos que no se confeccionaron según el marco | Evento | Por estados: en curso, cerrado. | Markdown con encabezado YAML, un archivo por incorporación en `docs/intake/` |
| **Pedido** | Opcional: el trabajo empieza con un pedido que trae archivos, o con un pedido que hay que poder rastrear | Evento | Por estados: recibido, en análisis, analizado, cerrado, descartado. Los originales no se editan. | Una carpeta por pedido en `requests/`, con el registro en Markdown con encabezado YAML, los originales y sus transcripciones |
| **Señal** | Opcional: un rol encuentra un problema en un artefacto de otro rol y no lo resuelve en el momento | Evento | Por estados: abierta, resuelta, descartada. Se conserva después de resolverse. | Markdown con encabezado YAML, un archivo por señal en `signals/`, o un issue de la herramienta de la organización con etiquetas |
| **Ejemplo** | Opcional: trabajan agentes | Sistema | Acumulativo. | El soporte del artefacto que ejemplifica |
| **Tutorial** | Opcional: hay personas que tienen que aprender el sistema usándolo | Sistema | Acumulativo. | Texto con código |
| **Explicación** | Opcional: hay que entender un tema y las decisiones no lo explican | Sistema | Acumulativo. | Texto |
| **EspecificaciónImplementación** | Opcional: quien codifica un componente necesita reunir lo que dicen de él varios artefactos | Sistema, por componente | Acumulativo, con versiones. Cada unidad de trabajo actualiza su cobertura. | Texto con referencias por identificador; TODO.md como vista generada del trabajo abierto del componente |
| **Skill** | Opcional: un agente produce el artefacto o realiza la tarea | Sistema | Acumulativo, con versiones. Se regenera cuando cambia la ficha de la que deriva. | Carpeta con `SKILL.md`, según la especificación Agent Skills |
| **Rol** | Opcional: un agente ejerce el rol | Sistema | Acumulativo, con versiones. La skill del rol y su subagente se regeneran cuando cambia. | Markdown, un archivo por rol en la carpeta `roles/` del marco |

La vigencia es propia de cada artefacto concreto y cambia con el tiempo: se registra en cada artefacto, con los mecanismos de la sección 5.

### Qué produce un cambio

Todo cambio tiene el piso del marco (sección 6, Qué produce un cambio): su tarea, que cita de dónde viene el cambio (una cuestión, el pedido de una persona, una idea que se evalúa o una falla); las decisiones que se tomaron, cada una en su Cuestión con su motivo; y al menos un caso ejecutable que lo verifica o, cuando no cambia comportamiento, como en la corrección de una guía, la comprobación que se hizo, en la evidencia de la tarea. Además del piso:

- Crea o actualiza el modelo de Estado, la LógicaDecisión, la API, el RecursoCompartido o el ModeloAmenazas cuando cumple la condición de la tabla anterior.
- Cuando trata datos personales o sensibles, su tarea tiene el tratamiento de esos datos, y el agente avisa de las normas que pueden aplicar (marco, sección 6, Datos personales o sensibles).
- Actualiza los artefactos que el proyecto ya tiene y el cambio toca, para que ninguno quede diciendo algo que ya no vale. Se encuentran buscando en el proyecto; cuando usa la skill artifact-index, su consulta de impacto los lista.
- Suma un artefacto opcional solo cuando un problema real lo pide: alguien no pudo actuar, o algo falló, porque faltaba; o lo pide una persona, un contrato o una norma. La tarea registra el problema junto al artefacto.

Cuando el cambio crea o actualiza un artefacto que no es una cuestión ni un caso, su tarea tiene una sección **Artefactos**: una tabla con cada uno, si se crea o se actualiza, y el motivo (la condición que cumple, el cambio que lo toca o el problema que lo pidió). La escribe quien toma el cambio, y una persona puede revisarla ahí. La unidad de trabajo es la tarea de la herramienta de tareas (task-map) o el ítem de la herramienta de la organización.

### Cómo se construye un componente

Por omisión, un componente se construye a partir de su tarea: la orden, las decisiones que cita y sus casos, escritos antes del código cuando el comportamiento ya está decidido. Quien codifica detiene la tarea con su causa (falta, contradicción, ambigüedad) cuando algo no está dicho, en vez de suponerlo. Lo que sigue aplica cuando el proyecto usa la EspecificaciónImplementación y los roles.

En ese caso, un componente se construye a partir de su EspecificaciónImplementación cuando su Cobertura está completa, o con los faltantes que aceptó una persona. Cada rol crea sus propias tareas en la unidad de trabajo del cambio:

- **QA** escribe los casos de aceptación de la GuíaEjecuciónCasos a partir de los requisitos, la lógica de decisión y los contratos, antes del código. Lo que un generador ya verifica con sus propias pruebas cuenta como resuelto; las pruebas unitarias internas las escribe quien codifica.
- **Construcción** divide el componente en tareas de construcción, subtareas de la unidad de trabajo. Cada una es un tramo que termina con casos pasando: su orden referencia por identificador los criterios de aceptación, reglas y operaciones de la especificación que cubre, y su criterio de terminada nombra los casos. Cada criterio, regla y operación de la especificación queda asignado a una tarea. Las dependencias dan las tandas del plan.
- **Quien codifica** detiene la tarea con su causa (falta, contradicción, ambigüedad) cuando la especificación no dice algo, en vez de suponerlo, y registra una Señal para el rol que provee el artefacto; la tarea la espera.
- **Verifican otros.** QA ejecuta los casos. Un agente de Construcción que no codificó la tarea, con contexto limpio y solo la tarea, la especificación con sus referencias y el cambio, revisa si el cambio cumple lo que se le asignó, si hace algo no pedido y si lo que no cumple figura entre los faltantes. Los dos resultados van al Registro de la tarea, que se cierra con esa evidencia; la acepta una persona con autoridad sobre Construcción.

Cada faltante de la Cobertura lo resuelve el rol que aporta el artefacto que falta, y las tareas de construcción que lo necesitan esperan a que se resuelva; un faltante encontrado al codificar le llega a ese rol como una Señal. El TODO.md del componente es optativo: una vista de su trabajo abierto generada a partir de las tareas (el comando `todo` de task-map), no una lista propia.

---

## 4. Técnicas del dominio

Además de las técnicas del marco, el desarrollo de software usa estas técnicas propias:

| Técnica | Configuración | Descripción |
|---|---|---|
| **Estructura ADR** | Argumentativa | Organiza una decisión en contexto, decisión, estado y consecuencias, según Michael Nygard, *Documenting Architecture Decisions* (2011). |
| **Especificación OpenAPI, AsyncAPI, Protocol Buffers o WSDL** | Descriptiva | Especificación legible por máquina de una interfaz entre sistemas: operaciones, mensajes y esquemas de datos. |
| **STRIDE** | Descriptiva | Clasificación de amenazas en suplantación, manipulación, repudio, divulgación de información, denegación de servicio y elevación de privilegios (Kohnfelder y Garg, Microsoft, 1999). |
| **Diagrama de clases, de estados y de despliegue** | Descriptiva | Diagramas de [UML](https://www.omg.org/spec/UML/) (OMG) para la estructura, los estados y la distribución física del sistema. |
| **Entradas según *Keep a Changelog*** | Narrativa | Convención para el RegistroCambios: una entrada por versión, con los cambios agrupados por tipo. |

---

## 5. Vigencia

El atributo de vigencia del marco (sección 6) se expresa en este dominio con el mecanismo que ofrece cada soporte:

| Soporte | Mecanismo |
|---|---|
| OpenAPI | El campo `deprecated` en operaciones, parámetros y esquemas |
| AsyncAPI y JSON Schema | La anotación `deprecated` de JSON Schema en los esquemas |
| Protocol Buffers | La opción `deprecated` |
| WSDL | Líneas en el elemento `documentation`, como indica la ficha API: el formato no tiene un mecanismo propio |
| GraphQL | La directiva `@deprecated(reason:)` |
| Interfaces HTTP en ejecución | Las cabeceras `Deprecation` (RFC 9745), con la fecha desde la que es obsoleto, y `Sunset` (RFC 8594), con la fecha de retiro |
| A2A y MCP | El CatálogoArtefactos |

Los datos de la obsolescencia que un soporte no admite, como el reemplazo o la nota, los registra el CatálogoArtefactos o una extensión del propio soporte. El reemplazo se referencia siempre por identificador.

Las interfaces publicadas, es decir, las API que otros sistemas consumen, son el caso más frecuente de obsolescencia con período de transición: quienes las consumen necesitan tiempo para pasar al reemplazo, y la fecha de retiro les indica hasta cuándo pueden seguir usándolas.

### Ramas

Cuando el proyecto trabaja con más de una rama, su estrategia de ramas es una decisión, en una Cuestión o, cuando el proyecto las usa, en una DecisiónArquitectura: cuál es la rama de entrega, cuándo una unidad de trabajo abre su propia rama y cómo se integra. La aplica Gestión de configuración y cambios. La unidad de trabajo registra la rama en la que vive: la tarea en la herramienta de tareas (el campo `branch` de task-map) o el ítem de la herramienta de la organización. Incluir la unidad de trabajo en una rama creada para otra lo decide Gestión de configuración y cambios y se registra en la unidad que se incorpora, con la rama y el motivo. Lo integrado en la rama de entrega es vigente; lo que vive solo en una rama de trabajo es propuesto (sección 6 del marco, Vigencia y ramas).

### Prueba del receptor

La prueba del receptor del marco (sección 6) es opcional, como los artefactos que comprueba. Cuando el proyecto la usa, aplica en este dominio a la DecisiónArquitectura, el RequisitoFuncional, el RequisitoNoFuncional y la LógicaDecisión cuando pasan a `accepted`, y a la revisión disparada de los artefactos acumulativos. En los cuatro tipos por estados se registra en los campos del encabezado `recipient-check`, con la fecha, y `recipient-roles`, con los roles que lo requieren y no encontraron faltas abiertas; en los artefactos acumulativos, su resultado acompaña a la revisión. El hook de autoridad (`hooks/authority_guard.py`) le avisa a la persona cuando un artefacto pasa a `accepted` sin `recipient-check`, y no bloquea el cambio. La skill recipient-check la ejecuta con un agente de cada rol que lo requiere.

---

## Antecedentes

| Antecedente | Aporte |
|---|---|
| **IETF, RFC 9745 y RFC 8594** | Mecanismos estándar para declarar la obsolescencia y la fecha de retiro de un recurso HTTP. |
| **ISO/IEC/IEEE 12207** y **RUP** | Procesos técnicos del ciclo de vida del software y disciplinas del proceso unificado, que sirven de referencia para el conjunto de roles. |
| **ISO/IEC/IEEE 15289** | Contenido de los artefactos del ciclo de vida según tipos genéricos (descripción, plan, política, procedimiento, informe, solicitud, especificación), vinculados con los procesos de ISO/IEC/IEEE 15288 y 12207. |
| **Architecture Decision Records** (Michael Nygard, 2011) | Estructura para registrar decisiones de arquitectura: contexto, decisión, estado y consecuencias. |
| ***Site Reliability Engineering*** (Google, 2016) e **ITIL 4** | Referencia para el rol de Operación y sus artefactos. |
| ***The New SDLC With Vibe Coding*** (Google, 2026) | Desarrollo de software con agentes: el contexto que necesitan y la verificación como foco del trabajo. |

---

## Referencias

- ISO/IEC/IEEE 12207, *Systems and software engineering — Software life cycle processes*.
- Philippe Kruchten, *The Rational Unified Process: An Introduction*.
- ISO/IEC/IEEE 15289, *Systems and software engineering — Content of life-cycle information items (documentation)*.
- Michael Nygard, *Documenting Architecture Decisions*, 2011: <https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions>
- Betsy Beyer, Chris Jones, Jennifer Petoff y Niall Richard Murphy (eds.), *Site Reliability Engineering*, Google, 2016: <https://sre.google/books/>
- Axelos, *ITIL 4*.
- Loren Kohnfelder y Praerit Garg, *The Threats to Our Products* (STRIDE), Microsoft, 1999.
- *Keep a Changelog*: <https://keepachangelog.com/>
- IETF, RFC 9745, *The Deprecation HTTP Response Header Field*: <https://www.rfc-editor.org/rfc/rfc9745>
- IETF, RFC 8594, *The Sunset HTTP Header Field*: <https://www.rfc-editor.org/rfc/rfc8594>
- OpenAPI Initiative, *OpenAPI Specification*: <https://spec.openapis.org/oas/latest.html>
- *AsyncAPI Specification*: <https://www.asyncapi.com/docs/reference/specification/latest>
- Google, *Protocol Buffers*: <https://protobuf.dev/>
- W3C, *Web Services Description Language (WSDL) 1.1*: <https://www.w3.org/TR/2001/NOTE-wsdl-20010315>
- *Agent Skills Specification*: <https://agentskills.io/specification>
- OMG, *Decision Model and Notation (DMN)*: <https://www.omg.org/spec/DMN/>
- OMG, *Unified Modeling Language (UML)*: <https://www.omg.org/spec/UML/>
- Addy Osmani, Shubham Saboo y Sokratis Kartakis, *The New SDLC With Vibe Coding*, Google, 2026. Resumen de los autores: <https://addyosmani.com/blog/new-sdlc-vibe-coding/>
