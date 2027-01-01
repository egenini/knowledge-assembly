<!-- source: glossary.md | source-hash: sha256:e5adddcd73391462a1f3a2ea49cb1ce531896d27b8bee2c45d044d7edc667717 -->
# Diccionario

Los términos de Knowledge Assembly, con su nombre en inglés. Es el Diccionario (Glossary) propio del marco: cada traducción, ficha, rol y skill usa estos términos. Los nombres en castellano surgen de la decisión de traducción registrada en la cuestión C-009 del marco.

| Término | Inglés | Definición | Evitar | Fuente | Relacionados |
|---|---|---|---|---|---|
| Actividades | Activity model | Modelo de un proceso de negocio o caso de uso: sus pasos, el actor de cada uno, las decisiones que cambian el recorrido y sus resultados, como diagrama de actividades UML o BPMN. | Diagrama de flujo | Tabla del dominio | LógicaDecisión |
| Alcance | Scope | Lo que cubre un artefacto: una unidad de trabajo, el sistema o un evento. |  | Knowledge Assembly, sección 6 |  |
| Análisis | Analysis | Rol responsable de la necesidad que el sistema debe resolver y de sus reglas. |  | Tabla del dominio, sección 1 |  |
| AnálisisIncidente | Incident analysis | Explicación sin culpables de por qué ocurrió un incidente y qué se cambia para evitarlo. | Postmortem (como nombre del artefacto) | Tabla del dominio | RegistroIncidentes |
| API | API | Especificación de una interfaz que el sistema expone a otros sistemas, como OpenAPI, AsyncAPI, Protocol Buffers o WSDL. | Contrato (solo) | Tabla del dominio | RecursoCompartido, RegistroConsumidores |
| Arquitectura | Architecture | Rol responsable de la estructura del sistema, sus límites y su relación con otros sistemas. |  | Tabla del dominio, sección 1 |  |
| Artefacto | Artifact | Artefacto de comunicación: unidad que lleva conocimiento de quien lo produce a un receptor, una persona o un agente, para una necesidad, en el soporte que sea. |  | Knowledge Assembly, sección 1 | Ficha, Receptor, Necesidad, Soporte |
| Autoridad | Authority | Potestad de una persona en un rol para aceptar, reemplazar o descartar el contenido declarativo de un artefacto; un agente propone y nunca acepta. | Aprobación (sola) | Knowledge Assembly, sección 5 | Rol, Cuestión |
| Bloque | Block | Parte de un artefacto con contenido propio, configuración textual, función textual y técnica. | Sección (como sinónimo) | Knowledge Assembly, sección 3 | Ficha, Técnica |
| CatálogoArtefactos | Artifact catalog | Tipo general y artefacto concreto que dice qué artefactos tiene un sistema, dónde está cada uno, quién lo provee y si está vigente; también lista los artefactos incorporados y las fuentes externas. | Índice | Knowledge Assembly, sección 2 | Fuente externa, InformeIncorporación |
| CatálogoMonitoreo | Monitoring catalog | Referencia de lo que se observa del sistema: métricas, logs y alertas con sus umbrales y procedimientos. |  | Tabla del dominio | ObjetivosServicio, GuíaOperación |
| Ciclo de vida | Life cycle | Cómo evoluciona un artefacto: acumulativo, por estados, o integrado en otro artefacto al entregarse. |  | Knowledge Assembly, sección 6 | Vigencia |
| Clase | Class model | Modelo de la estructura del código de un componente: clases o módulos, responsabilidades y dependencias. |  | Tabla del dominio | EspecificaciónImplementación |
| Configuración textual | Text type | Cómo se organiza un texto: narrativa, descriptiva, expositiva, argumentativa, instructiva. |  | Knowledge Assembly, sección 3 | Función textual |
| Construcción | Construction | Rol responsable de la implementación. |  | Tabla del dominio, sección 1 |  |
| Cuestión | Question | Registro de un tema de trabajo como pregunta abierta, con contexto, estado actual, posiciones y decisión; las cuestiones forman un grafo (IBIS). | Issue, Tema | Tabla del dominio | Autoridad |
| Datos | Data model | Modelo de lo que el sistema persiste: tablas o colecciones, campos, claves, relaciones, sensibilidad y retención. | Esquema de base de datos (como sinónimo) | Tabla del dominio | Dominio |
| DecisiónArquitectura | Architecture decision | Registro de una decisión que afecta la estructura del sistema, sus límites o su relación con otros sistemas, con contexto, opciones, decisión y consecuencias (ADR, Nygard). | ADR (como nombre del artefacto) | Tabla del dominio | Rol, Autoridad |
| Despliegue | Deployment | Rol responsable de poner el sistema en servicio. |  | Tabla del dominio, sección 1 |  |
| Despliegue (modelo) | Deployment model | Modelo de la distribución física del sistema: nodos, entornos, componentes y conexiones. |  | Tabla del dominio | GuíaEntornoEjecución |
| Diccionario | Glossary | Tipo general y artefacto concreto con los términos que usa un sistema y su sentido en él: el lenguaje que comparten todos los roles y agentes. | Glosario | Knowledge Assembly, sección 2 | Dominio |
| Diseño | Design | Rol responsable de cómo se resuelve por dentro cada parte del sistema. |  | Tabla del dominio, sección 1 |  |
| Dominio | Domain model | Modelo de los conceptos de negocio que maneja el sistema, sus atributos y relaciones, con los términos del diccionario. |  | Tabla del dominio | Diccionario |
| Ejemplo | Example | Tipo general: una instancia completa y real de un artefacto que muestra cómo se escribe. | Muestra | Knowledge Assembly, sección 2 | Ficha |
| Ensamble de conocimiento | Knowledge assembly | Artefacto compuesto raíz que reúne los artefactos de comunicación sobre un sistema, de los tipos que cubren cada necesidad, para comunicar a cada receptor lo que necesita para actuar. El marco, Knowledge Assembly, lo describe y da las fichas para construirlo. | Documentación (como su nombre) | Knowledge Assembly, sección 2 | Artefacto, Especificación |
| Especificación | Specification | Tipo general y artefacto compuesto que reúne lo que se debe cumplir. |  | Knowledge Assembly, sección 2 | GuíaReferencia |
| EspecificaciónImplementación | Implementation specification | Artefacto compuesto con todo lo que necesita quien codifica un componente, y un bloque de cobertura con lo resuelto y lo que falta. |  | Tabla del dominio | Skill |
| Estado | State model | Modelo del ciclo de vida de una entidad: estados, eventos y transiciones. |  | Tabla del dominio | Dominio |
| Explicación | Explanation | Tipo general que ayuda a entender por qué algo es como es (Diátaxis). |  | Knowledge Assembly, sección 2 | DecisiónArquitectura, AnálisisIncidente |
| Ficha | Sheet | Descripción de un tipo concreto de artefacto: sus atributos, bloques, fuentes y criterios de aceptación, reglas propias y un ejemplo. | Plantilla (como sinónimo) | Knowledge Assembly, sección 3 | Bloque, Skill |
| Fuente externa | External source | Artefacto con otro responsable que el sistema usa pero no incorpora; se referencia, se registra su hash y se verifica antes de usarlo. |  | Knowledge Assembly, sección 5 | CatálogoArtefactos |
| Función textual | Text function | Lo que un texto hace con su receptor: informativa, apelativa, vinculante, de contacto, declarativa. |  | Knowledge Assembly, sección 4 | Configuración textual |
| Gestión de configuración y cambios | Configuration and Change Management | Rol responsable de las versiones, las entregas y el control de los cambios. |  | Tabla del dominio, sección 1 |  |
| Gestión del marco | Framework Management | Rol responsable del marco mismo: su aplicación a cada dominio, las fichas, los roles, las skills y los subagentes, y su mejora. |  | Knowledge Assembly, sección 5 | Mejora |
| GuíaBuenasPrácticas | Good-practices guide | Guía práctica con las prácticas que el equipo adopta para una tecnología, cada una con su razón y un ejemplo. | Estándar de codificación (solo) | Tabla del dominio | Clase |
| GuíaConfiguración | Configuration guide | Guía práctica con cada parámetro que lee el sistema, su valor u origen en cada entorno y cómo aplicarlo. |  | Tabla del dominio | GuíaEntornoEjecución |
| GuíaDeUso | User guide | Guía práctica que les dice a los usuarios finales cómo usar el sistema, una tarea por página. | Manual | Tabla del dominio | UI |
| GuíaEjecuciónCasos | Test execution guide | Guía práctica con los casos que verifican cada requisito, regla y contrato, cómo ejecutarlos y su evidencia. | Plan de pruebas | Tabla del dominio | RequisitoFuncional |
| GuíaEntornoDesarrollo | Development environment guide | Guía práctica que prepara un entorno para trabajar en el sistema. |  | Tabla del dominio | GuíaEntornoEjecución |
| GuíaEntornoEjecución | Runtime environment guide | Guía práctica que crea un entorno donde se ejecuta el sistema. |  | Tabla del dominio | Despliegue (modelo) |
| GuíaOperación | Operations guide | Guía práctica con los procedimientos de operación, uno por situación (runbook). | Runbook (como nombre del artefacto) | Tabla del dominio | CatálogoMonitoreo |
| GuíaPráctica | How-to guide | Tipo general que dice cómo realizar una tarea (Diátaxis). | Manual | Knowledge Assembly, sección 2 | Tutorial |
| GuíaReferencia | Reference | Tipo general que describe algo para consultarlo (Diátaxis). |  | Knowledge Assembly, sección 2 | Especificación |
| InformeIncorporación | Intake report | Registro de una incorporación de artefactos existentes que no se confeccionaron según el marco: qué se revisó, la evaluación contra cada ficha, las decisiones y las confirmaciones. |  | Tabla del dominio | CatálogoArtefactos, Fuente externa |
| LógicaDecisión | Decision logic | Artefacto que establece qué resultado corresponde a cada combinación de condiciones, como tabla de decisión DMN; su origen es el sistema o una fuente externa. | Reglas de negocio (solo) | Tabla del dominio | Fuente externa |
| ModeloAmenazas | Threat model | Referencia de los activos, las amenazas sobre ellos (STRIDE) y los controles que los protegen. |  | Tabla del dominio | RequisitoNoFuncional |
| Necesidad | Need | Lo que un receptor necesita de un artefacto: aprender, realizar una tarea, consultar, entender, saber qué pasó, conocer los límites, verificar el resultado. | Propósito (solo) | Knowledge Assembly, sección 2 | Tipo general |
| ObjetivosServicio | Service objectives | Niveles de servicio comprometidos (SLI, SLO, SLA) con sus metas y presupuestos de error. |  | Tabla del dominio | CatálogoMonitoreo |
| Obligatoriedad | Obligation | Si un proyecto usa un artefacto por omisión, con una condición u opcionalmente; dentro de un artefacto, si un bloque es obligatorio, condicional u opcional. |  | Knowledge Assembly, sección 6 |  |
| Operación | Operations | Rol responsable del funcionamiento diario del sistema, su observación y sus niveles de servicio. |  | Tabla del dominio, sección 1 |  |
| Presentación | Presentation | Explicación que le cuenta a una persona que no conoce un sistema qué problema resuelve, cómo se ve en uso, qué puede hacer con él, qué no hace y cómo empezar; es el README del repositorio. | README (como nombre del artefacto) | Tabla del dominio | GuíaDeUso, Skill |
| Prueba del receptor | Recipient check | Comprobación de que cada rol que requiere un artefacto puede actuar con él, hecha por un actor de ese rol que no lo redactó, antes de que el artefacto se acepte. | Revisión (sola) | Knowledge Assembly, sección 6 | Receptor, Autoridad, Suficiencia |
| QA | QA | Rol responsable del aseguramiento de la calidad: que el sistema cumpla lo especificado. |  | Tabla del dominio, sección 1 |  |
| Receptor | Recipient | Quien recibe un artefacto: una persona o un agente. | Audiencia | Knowledge Assembly, sección 2 | Necesidad |
| RecursoCompartido | Shared resource | Descripción de lo que un sistema comparte con otros sin un contrato de interfaz: archivos, tablas o elementos copiados. |  | Tabla del dominio | RegistroConsumidores |
| Registro | Record | Tipo general que dice qué pasó, en orden. | Log (solo) | Knowledge Assembly, sección 2 | RegistroCambios, RegistroIncidentes |
| RegistroCambios | Changelog | Registro de los cambios de cada versión del sistema, según Keep a Changelog. | Notas de versión | Tabla del dominio | Gestión de configuración y cambios |
| RegistroConsumidores | Consumer registry | Registro de qué componente consume qué interfaz de otro sistema y qué operaciones o recursos usa. |  | Tabla del dominio | API, RecursoCompartido |
| RegistroIncidentes | Incident log | Registro de cada incidente en orden: detección, impacto, acciones y resolución. |  | Tabla del dominio | AnálisisIncidente |
| RequisitoFuncional | Functional requirement | Una capacidad que ofrece el sistema, con su necesidad, su comportamiento y sus criterios de aceptación. | Historia de usuario (como sinónimo) | Tabla del dominio | LógicaDecisión, GuíaEjecuciónCasos |
| RequisitoNoFuncional | Non-functional requirement | Una condición de calidad medible, escrita como escenario de atributo de calidad. |  | Tabla del dominio | ObjetivosServicio |
| Rol | Role | Conjunto de preocupaciones, situaciones y autoridad que ejerce una persona o un agente; también el artefacto que lo describe y es la fuente de su skill de rol. | Actor (como sinónimo) | Knowledge Assembly, sección 5 | Autoridad, Skill |
| Secuencia | Sequence model | Modelo de una interacción entre componentes o sistemas en el orden de sus mensajes. |  | Tabla del dominio | API |
| Seguridad | Security | Rol responsable de la gestión de las amenazas y la protección de los datos. |  | Tabla del dominio, sección 1 |  |
| Señal | Signal | Registro de un problema que un rol encuentra en un artefacto que provee otro rol, dirigido al rol que lo resuelve, con su tipo, artefacto, bloque y resolución; se conserva para contar las que se repiten. | Ticket, bug (como sinónimos) | Knowledge Assembly, sección 5 | Rol, Cuestión |
| Skill | Skill | Artefacto compuesto que le dice a un agente cómo realizar una tarea o producir un artefacto, según la especificación Agent Skills. |  | Tabla del dominio | Ficha, Rol |
| Soporte | Medium | La forma que toma un artefacto y dónde vive: un documento, una especificación formal como un contrato OpenAPI, un modelo en una herramienta de modelado, un diagrama, un video. | Formato (solo) | Knowledge Assembly, sección 6 | Estructura, Artefacto |
| Suficiencia | Sufficiency | Si un artefacto contiene todo lo que su receptor necesita para la necesidad a la que sirve. | Completitud | Knowledge Assembly, sección 6 |  |
| Técnica | Technique | Forma concreta de expresar un bloque: una tabla, un diagrama, un texto paso a paso. |  | Knowledge Assembly, sección 3 | Bloque |
| Tipo general | General type | Tipo de artefacto según su propósito (tutorial, guía práctica, referencia, especificación, explicación, catálogo de artefactos, diccionario, ejemplo, registro) del que derivan los artefactos concretos. |  | Knowledge Assembly, sección 2 | Necesidad |
| Tutorial | Tutorial | Tipo general que enseña haciendo (Diátaxis). |  | Knowledge Assembly, sección 2 | GuíaPráctica |
| UI | UI model | Modelo de la interfaz de usuario: navegación, pantallas y mensajes. |  | Tabla del dominio | GuíaDeUso |
| Vigencia | Currency | Si un artefacto todavía describe el sistema; un artefacto que ya no lo hace es obsoleto. | Validez | Knowledge Assembly, sección 6 | Ciclo de vida |
