<!-- source: knowledge-assembly.md | source-hash: sha256:7a41fc6ede068fdfb8fa7c00656de1865e5b6fed53af5205b77aa3a47d487fe5 -->
# Knowledge Assembly

Este marco clasifica los artefactos de comunicación que llevan el conocimiento sobre un sistema. Su objetivo es comunicar, no documentar: tiene éxito cuando quien recibe un artefacto, persona o agente, actúa correctamente con él (sección 1, Éxito de la comunicación). *Sistema* designa aquí, en sentido amplio, aquello sobre lo que tratan los artefactos: un sistema de software, un proceso de una organización o una normativa. La aplicación del marco al desarrollo de software está en [Artefactos del desarrollo de software](domains/software-development.md).

Los artefactos se dirigen a dos tipos de receptor: **personas** y **agentes**. El marco clasifica los artefactos según cuatro ejes: su **propósito**, su **configuración textual**, su **función textual** y el **rol** que los origina. Cada artefacto se compone de **bloques**; cada configuración textual prescribe una o más **técnicas**, y cada artefacto privilegia uno o más **soportes**.

```mermaid
flowchart LR
    R[Receptor] --> P[Propósito] --> C[Configuración textual] --> T[Técnica] --> S[Soporte]
```

El marco es una aproximación y está en evolución. El artefacto compuesto que reúne a todos los demás es el **ensamble de conocimiento** de un sistema (sección 2). El marco, Knowledge Assembly, lo describe: qué artefactos llevan el conocimiento de un sistema, qué contiene cada uno, quién lo provee y quién lo recibe. No prescribe una serie de pasos.

---

## 1. Modelo de comunicación

Un artefacto es un acto de comunicación. El marco se apoya en el modelo de la comunicación de Roman Jakobson (*Lingüística y poética*, 1960), que distingue seis elementos. Cada elemento tiene su correspondencia en el marco:

| Elemento de Jakobson | En el marco |
|---|---|
| **Emisor** | El rol que origina el artefacto (sección 5). |
| **Receptor** | La persona o el agente que lo recibe (sección 2). |
| **Mensaje** | El contenido del artefacto, organizado en bloques según una configuración textual (sección 3). |
| **Código** | La técnica con la que se construye cada bloque (sección 3). |
| **Canal** | El soporte del artefacto (sección 6). |
| **Contexto** | El sistema sobre el que trata el artefacto. |

Jakobson asocia a cada elemento una función del lenguaje. Tres de ellas se corresponden con funciones textuales de Brinker que usa el marco (sección 4): la referencial con la informativa, la conativa con la apelativa y la fática con la de contacto.

### Éxito de la comunicación

El objetivo del marco es comunicar, no documentar. Documentar se verifica con la existencia de los artefactos; comunicar, con lo que el receptor hace con ellos. La comunicación tiene éxito cuando el receptor, persona o agente, actúa correctamente con lo que recibe, sin preguntar lo que debió estar escrito y sin adivinar. Que el artefacto exista es necesario y no alcanza, y un artefacto que ningún receptor necesita para actuar es un defecto (Suficiencia, sección 6).

El éxito se verifica en tres momentos, cada uno con su mecanismo:

| Momento | Pregunta | Cómo se verifica |
|---|---|---|
| **Encuentra** | ¿El receptor llega a lo que necesita, y solo a eso? | El contexto que necesita un elemento, armado con las referencias entre artefactos (sección 7), y el CatálogoArtefactos, que dice qué existe y qué está vigente. |
| **Puede actuar** | Con el artefacto y su contexto, ¿cada receptor puede hacer su trabajo? | La prueba del receptor, antes de aceptar el artefacto (sección 6). |
| **Actuó bien** | En el uso, ¿el receptor actuó sin que lo corrijan, sin preguntar y sin adivinar? | La ausencia de las señales de mejora que indican una falla de comunicación (sección 5): la persona corrige al agente, el agente pregunta lo que debería estar escrito, no encuentra lo que necesita. Un cambio hecho para mejorar esto declara su efecto esperado y se comprueba después. |

El marco llama a lo que produce **artefacto de comunicación**, o artefacto a secas. Un documento es una de las formas que puede tomar un artefacto, como una especificación formal, un modelo, un diagrama o un video: la forma es su soporte (sección 6).

---

## 2. Receptor y propósito

El propósito de un artefacto surge de la necesidad de quien lo recibe. Los receptores son de dos tipos:

- **Persona:** aprende con el tiempo, recorre el material para orientarse y recuerda lo que leyó.
- **Agente:** trabaja con un contexto limitado que se carga según la tarea, inicia cada sesión desde lo que lee y toma de cada artefacto lo que necesita para actuar.

La clasificación por propósito parte del sistema de Divio ([documentation.divio.com/structure](https://documentation.divio.com/structure/)), que hoy continúa como [Diátaxis](https://diataxis.fr/) (Daniele Procida), y que distingue cuatro necesidades de una persona: aprender, resolver una tarea, consultar y entender. Al considerar al agente como receptor se suma la necesidad de conocer lo sucedido; además, aprender incorpora el Ejemplo y consultar incorpora el CatálogoArtefactos. El agente también necesita conocer los límites y verificar el resultado, que el marco trata como propiedades transversales a todos los tipos de artefacto. Estas incorporaciones corresponden a tipos de contexto para agentes que identifica el paper de Google *The New SDLC With Vibe Coding* (Osmani, Saboo y Kartakis, 2026): conocimiento, ejemplos, memoria y guardarraíles.

El ensamble de conocimiento de un sistema es el artefacto compuesto raíz (sección 3): reúne los artefactos sobre un sistema, de los tipos que cubren cada necesidad. Tiene el propósito de comunicar entre los roles, y con cada receptor, lo que necesita para actuar.

La Especificación y la GuíaReferencia se relacionan de dos maneras. La Especificación reúne las GuíaReferencia que establecen lo que el sistema debe ser y hacer, como los requisitos y los modelos. El CatálogoArtefactos y el Diccionario son GuíaReferencia de consulta que forman parte del ensamble de conocimiento fuera de la Especificación.

```mermaid
classDiagram
    direction TB
    class ArtefactoCompuesto
    class EnsambleConocimiento["Ensamble de conocimiento"]
    class Receptor
    class Persona
    class Agente
    class Tutorial
    class GuiaPractica["GuíaPráctica"]
    class GuiaReferencia["GuíaReferencia"]
    class Explicacion["Explicación"]
    class Especificacion["Especificación"]
    class CatalogoArtefactos["CatálogoArtefactos"]
    class Diccionario
    class Ejemplo
    class Registro

    Persona --|> Receptor
    Agente --|> Receptor
    EnsambleConocimiento --|> ArtefactoCompuesto
    Especificacion --|> ArtefactoCompuesto
    EnsambleConocimiento --> "1..*" Receptor : se dirige a
    EnsambleConocimiento o-- Tutorial
    EnsambleConocimiento o-- GuiaPractica
    EnsambleConocimiento o-- GuiaReferencia
    EnsambleConocimiento o-- Explicacion
    EnsambleConocimiento o-- Ejemplo
    EnsambleConocimiento o-- Registro
    EnsambleConocimiento o-- Especificacion
    Tutorial --|> GuiaPractica
    Especificacion o-- "1..*" GuiaReferencia
    CatalogoArtefactos --|> GuiaReferencia
    note for Especificacion "Reúne las GuíaReferencia que establecen lo que el sistema debe ser y hacer"
    note for GuiaReferencia "De especificación, dentro de la Especificación; de consulta, como el CatálogoArtefactos y el Diccionario"
    Diccionario --|> GuiaReferencia
```

### Necesidades por receptor

| Necesidad | Artefacto | Persona | Agente |
|---|---|:---:|:---:|
| Aprender | Tutorial | ✓ | ¹ |
| Aprender | Ejemplo | ✓ | ✓ |
| Resolver una tarea | GuíaPráctica | ✓ | ✓ |
| Consultar | GuíaReferencia, Especificación², CatálogoArtefactos, Diccionario | ✓ | ✓ |
| Entender | Explicación | ✓ | ✓ |
| Conocer lo sucedido | Registro | ✓ | ✓ |

¹ El agente aprovecha los ejemplos del tutorial; su progresión formativa responde a una necesidad de las personas.

² Consultar la Especificación es consultar en conjunto las GuíaReferencia que establecen lo que el sistema debe ser y hacer.

Para aprender, el Tutorial forma a una persona de manera progresiva y el Ejemplo enseña con un caso resuelto. Un agente aprende del ejemplo dentro de su contexto (aprendizaje en contexto, *in-context learning*) durante la sesión en la que lo recibe. El Tutorial responde a una necesidad propia de las personas: formarse de manera progresiva y conservar lo aprendido. Un agente puede leerlo, y lo que aprovecha de él son los casos resueltos que contiene, es decir, sus ejemplos.

Para el agente, la GuíaReferencia y la Explicación tienen un peso mayor que para una persona: la referencia le aporta el conocimiento del sistema que no trae consigo, y la explicación le da el porqué que necesita para decidir ante una ambigüedad. El CatálogoArtefactos, el Ejemplo y el Registro le resultan imprescindibles; para una persona son un apoyo.

### Propiedades transversales

Dos necesidades del agente atraviesan todos los tipos de artefacto y se resuelven con elementos del marco:

- **Conocer los límites.** Los límites surgen de la función textual de los bloques (sección 4) y de la autoridad del rol que los origina (sección 5): un bloque apelativo, obligativo o declarativo establece lo que el agente respeta, y el rol indica quién puede cambiarlo. Bloques con esta función aparecen en artefactos de cualquier tipo.
- **Verificar el resultado.** Cada tarea va acompañada de criterios que permiten comprobar su resultado: un bloque de verificación en la GuíaPráctica y, en cada dominio, los artefactos de verificación que correspondan.

### Tipos de artefacto por propósito

| Artefacto | Necesidad | Descripción |
|---|---|---|
| **Tutorial** | Aprender | Se resume como "aprender haciendo". Guía a quien lee en los primeros pasos para que tenga una experiencia positiva y adquiera un conocimiento básico. Es introductorio y está orientado a lo que se defina que un principiante debe saber. Está escrito para que quien lee haga mientras aprende. Ejemplo: crear un proyecto web en un lenguaje determinado con un "hola mundo" y luego agregar lo que se deba saber, como persistencia. Los conceptos (persistencia, MVC) se tratan en una Explicación. El tutorial es un tipo de guía práctica. |
| **GuíaPráctica** | Resolver una tarea | Responde a "¿cómo puedo…?". Está orientada a resolver un problema o una cuestión real y contiene los pasos necesarios para hacerlo. Ejemplos: habilitar SSL en un sistema, crear una imagen con Docker. |
| **GuíaReferencia** | Consultar | Describe lo que "hace" al sistema: lo más relevante y, cuando corresponde, el uso correcto de algún elemento (por ejemplo, los comandos que provee). Contiene lo necesario para poder intervenir en el sistema. |
| **Especificación** | Consultar | Artefacto compuesto (sección 3) que reúne las GuíaReferencia que establecen lo que el sistema debe ser y hacer, como los requisitos y los modelos. Puede tener bloques propios, como una introducción y el alcance. |
| **Explicación** | Entender | Aclara e ilumina un tema y amplía su cobertura. Analiza desde múltiples perspectivas: puede explicar por qué hoy hacemos las cosas como las hacemos o describir malas formas de hacerlas. Profundiza y enriquece el conocimiento. Ejemplo: por qué un servicio RESTful usa los métodos HTTP. |
| **CatálogoArtefactos** | Consultar | Es un tipo de GuíaReferencia cuyo tema son los propios artefactos. Lista los artefactos existentes con su contenido y la tarea para la que conviene leer cada uno. Permite cargar solo lo necesario para cada tarea. Antecedentes: AGENTS.md ([agents.md](https://agents.md/)), llms.txt ([llmstxt.org](https://llmstxt.org/)) y la carga progresiva de las skills de agentes. |
| **Diccionario** | Consultar | Es un tipo de GuíaReferencia en el que predomina la configuración Expositiva. Contiene las definiciones de palabras de distintos contextos (negocio, tecnología, etc.). Un modelo de dominio también es un diccionario. Incluye el **Diccionario de uso práctico**, que aborda la lengua desde su uso, con independencia de la norma culta (por ejemplo, la RAE). |
| **Ejemplo** | Aprender | Caso resuelto que muestra cómo se hace algo correctamente en el sistema. Sirve como modelo a imitar. Es el único tipo sin configuración habitual propia: toma la del artefacto que ejemplifica. |
| **Registro** | Conocer lo sucedido | Relata en orden lo que se hizo, lo que se decidió y en qué estado quedó el trabajo. Sirve para trazar cuándo, por qué y quién cambió algo; para entender cómo se llegó al estado actual; para aprender de lo ocurrido; para verificar el recorrido de un trabajo además de su resultado, y para retomar el trabajo desde donde se dejó. |

---

## 3. Configuración textual, bloques y técnicas

La configuración textual es la forma de organizar los elementos de un texto, entendido en sentido amplio como un conjunto de símbolos. Las cinco configuraciones corresponden a la tipología textual de Egon Werlich (*Typologie der Texte*, 1975): narración, descripción, exposición, argumentación e instrucción. Cada configuración prescribe una o más técnicas.

### Bloques

Un artefacto se compone de **bloques**. Cada bloque tiene su propia configuración textual, su función textual y su técnica. Una guía de operación, por ejemplo, combina un procedimiento (Instructivo, en texto paso a paso), un proceso de escalamiento (Narrativa, en BPMN), una tabla para decidir a quién escalar (Descriptiva, en DMN) y un ejemplo. La noción de bloque proviene de Information Mapping (Horn), donde cada bloque tiene un tipo de información; DITA aplica la misma idea con sus tópicos tipados.

Diátaxis advierte contra mezclar tipos dentro de un mismo documento, que en el marco es un mismo artefacto. El marco aplica esa disciplina a cada bloque: un bloque tiene una sola configuración y una sola función. El artefacto combina bloques de distinto tipo, y su tipo por propósito expresa la necesidad principal que cubre.

La configuración y la función de un artefacto son las predominantes entre sus bloques. Cada tipo de artefacto por propósito tiene una configuración predominante habitual, y un artefacto concreto puede tener otra: un modelo de secuencia es un tipo de GuíaReferencia, cuya configuración habitual es Descriptiva, y predomina en él la Narrativa porque relata interacciones ordenadas en el tiempo.

Según su composición, los artefactos son de dos tipos:

- **Artefacto simple:** se compone de bloques.
- **Artefacto compuesto:** reúne otros artefactos y puede tener bloques propios. Sus atributos (sección 6) se refieren al conjunto. El ensamble de conocimiento y la Especificación son artefactos compuestos.

```mermaid
classDiagram
    direction LR
    class Artefacto
    class ArtefactoSimple
    class ArtefactoCompuesto
    class Bloque
    class ConfiguracionTextual["ConfiguraciónTextual"]
    class FuncionTextual["FunciónTextual"]
    class Tecnica["Técnica"]
    ArtefactoSimple --|> Artefacto
    ArtefactoCompuesto --|> Artefacto
    ArtefactoSimple o-- "1..*" Bloque
    ArtefactoCompuesto o-- "1..*" Artefacto
    ArtefactoCompuesto o-- "0..*" Bloque
    Bloque --> ConfiguracionTextual : se organiza según
    Bloque --> FuncionTextual : cumple
    Bloque --> Tecnica : se construye con
```

### Configuraciones

```mermaid
classDiagram
    direction TB
    class ConfiguracionTextual["ConfiguraciónTextual"]
    class Narrativa
    class Descriptiva
    class Expositiva
    class Argumentativa
    class Instructivo
    class Tecnica["Técnica"]

    Narrativa --|> ConfiguracionTextual
    Descriptiva --|> ConfiguracionTextual
    Expositiva --|> ConfiguracionTextual
    Argumentativa --|> ConfiguracionTextual
    Instructivo --|> ConfiguracionTextual
    ConfiguracionTextual --> "1..*" Tecnica : prescribe

    class GuiaReferencia["GuíaReferencia"]
    class Explicacion["Explicación"]
    class GuiaPractica["GuíaPráctica"]
    class Diccionario
    class Registro
    GuiaReferencia --|> Descriptiva
    Registro --|> Narrativa
    Explicacion --|> Argumentativa
    GuiaPractica --|> Instructivo
    Diccionario --|> Expositiva
```

| Configuración | Descripción | Configuración habitual de | Técnicas |
|---|---|---|---|
| **Narrativa** | Acontecimientos ordenados. Incluye la descripción de procesos. | Registro | BPMN, diagrama de actividades, diagrama de secuencia, entradas cronológicas fechadas, línea de tiempo |
| **Descriptiva** | Presenta las características de una entidad (objeto, persona, animal, etc.) o de un lugar. Ejemplos: catálogos de exhibiciones o subastas, manual de anatomía. | GuíaReferencia, CatálogoArtefactos | Tabla de decisión DMN |
| **Expositiva** | Informa de manera objetiva sobre un tema, sin que prevalezca el punto de vista de quien escribe. Ejemplos: artículos de divulgación científica, manuales escolares. | Diccionario | Definición por género próximo y diferencia específica, glosario, modelo de dominio, mapa conceptual |
| **Argumentativa** | Expone una serie de razones para justificar una idea y convencer acerca de un punto de vista. Ejemplos: columnas de opinión, ensayos. | Explicación | Contexto/Explicación |
| **Instructivo** | Detalla de manera ordenada los pasos para realizar una actividad. Incluye los procedimientos. Ejemplo: recetas de cocina. | GuíaPráctica, Tutorial | TítuloTexto, texto paso a paso, diagrama de actividades, BPMN |

### Proceso y procedimiento

La Narrativa y el Instructivo se distinguen como el proceso y el procedimiento. Según ISO 9000:2015, un **proceso** es un conjunto de actividades relacionadas o que interactúan, que usan entradas para producir un resultado previsto, y un **procedimiento** es la forma especificada de llevar a cabo una actividad o un proceso. Horn plantea la misma distinción desde quien lee: el proceso responde a "¿cómo funciona?" y el procedimiento a "¿cómo lo hago?".

El proceso relata lo que ocurre y se organiza como Narrativa; el procedimiento indica cómo debe ejecutarlo alguien y se organiza como Instructivo. Un mismo proceso puede tener varios procedimientos, uno por actividad o por actor. Por eso BPMN y el diagrama de actividades son técnicas de ambas configuraciones.

### Complejidad y técnica

La complejidad del contenido decide la técnica:

- **Instructivo simple** (secuencia lineal de pasos): el texto paso a paso es adecuado.
- **Instructivo complejo** (condiciones, ciclos, pasos en paralelo o varios actores): la técnica es un diagrama de actividades o BPMN. El texto está desaconsejado: por comodidad suele ser la primera elección y, con esta estructura, su comprensión resulta muy difícil.
- **Lógica de decisión con pocas condiciones:** el texto es adecuado. **Con varias condiciones combinadas:** la técnica es una tabla de decisión DMN.

### Técnicas

| Técnica | Configuración | Descripción |
|---|---|---|
| **TítuloTexto** | Instructivo | El título expresa una pregunta o una descripción breve de la acción que el contenido describe. A continuación del contenido puede mostrarse un ejemplo de cómo usar o implementar lo que indica el título: un texto, una imagen con una aclaración al pie o un video, siempre sin una serie de pasos. Se aplica también a los diagramas BPMN. |
| **Texto paso a paso** | Instructivo | Secuencia numerada de pasos en texto. |
| **Diagrama de actividades** | Instructivo, Narrativa | Diagrama de actividades de [UML](https://www.omg.org/spec/UML/) (OMG). Representa un procedimiento o un proceso. |
| **BPMN** | Instructivo, Narrativa | Diagrama de procesos según [BPMN 2.0](https://www.omg.org/spec/BPMN/) (OMG). Representa un proceso, con el flujo entre actores o sistemas, o un procedimiento, con lo que debe hacer quien lo ejecuta. |
| **Diagrama de secuencia** | Narrativa | Diagrama de secuencia de [UML](https://www.omg.org/spec/UML/) (OMG). Representa interacciones ordenadas en el tiempo. |
| **Entradas cronológicas fechadas** | Narrativa | Relato de lo sucedido en entradas ordenadas por fecha. Es la técnica del Registro. |
| **Línea de tiempo** | Narrativa | Representación gráfica de acontecimientos sobre un eje temporal. |
| **Contexto/Explicación** | Argumentativa | Expone un contexto que sirve para comprender el porqué de la explicación. |
| **Definición por género próximo y diferencia específica** | Expositiva | Define un término por la clase a la que pertenece y el rasgo que lo distingue dentro de ella: "X es un Y que se distingue por Z". Proviene de Aristóteles (*Tópicos*). |
| **Glosario** | Expositiva | Lista de términos con sus definiciones. Es la técnica del Diccionario. |
| **Modelo de dominio** | Expositiva | Diagrama de clases de [UML](https://www.omg.org/spec/UML/) (OMG) con los conceptos de un dominio y sus relaciones. Es también una forma de diccionario. |
| **Mapa conceptual** | Expositiva | Red de conceptos unidos por relaciones rotuladas, según Joseph D. Novak. |
| **Tabla de decisión DMN** | Descriptiva | Tabla que asigna un resultado a cada combinación de condiciones, según [DMN](https://www.omg.org/spec/DMN/) (OMG). Un proceso BPMN puede invocarla desde una tarea de reglas. |

---

## 4. Función textual

La función textual indica qué hace un bloque con quien lo recibe. Sigue la tipología de funciones textuales de Klaus Brinker (*Linguistische Textanalyse*, 1985), que distingue cinco funciones: informativa, apelativa, obligativa, de contacto y declarativa.

La configuración textual y la función textual son independientes: la configuración define cómo se organiza el bloque y la función define qué efecto busca en quien lo recibe. Un mismo enunciado descriptivo, como "el sistema es stateless", cumple una función apelativa cuando expresa un principio que se debe respetar.

```mermaid
classDiagram
    direction TB
    class Bloque
    class FuncionTextual["FunciónTextual"]
    class Informativa
    class Apelativa
    class Obligativa
    class DeContacto["De contacto"]
    class Declarativa

    Bloque --> FuncionTextual : cumple
    Informativa --|> FuncionTextual
    Apelativa --|> FuncionTextual
    Obligativa --|> FuncionTextual
    DeContacto --|> FuncionTextual
    Declarativa --|> FuncionTextual
```

La función le indica a quien recibe el artefacto, sea una persona o un agente, cómo tratar su contenido.

| Función | Qué hace el bloque | Cómo se trata su contenido | Ejemplos |
|---|---|---|---|
| **Informativa** | Transmite un conocimiento sobre algo. | Como el estado vigente de lo que describe. Cambia cuando cambia aquello que describe. | GuíaReferencia, Diccionario, Explicación. |
| **Apelativa** | Busca que quien lo recibe actúe de cierta manera. | Como una norma o una indicación a seguir. | GuíaPráctica, Tutorial, principios, buenas prácticas. |
| **Obligativa** | Compromete a quien lo emite a cumplir algo. | Como un compromiso verificable del emisor. | Un contrato, un acuerdo de nivel de servicio, una especificación. |
| **De contacto** | Establece o mantiene la relación entre quien emite y quien recibe. | Como contexto de la relación. | Bienvenida en una guía de incorporación, agradecimiento a quienes contribuyeron, invitación a participar. |
| **Declarativa** | Crea la realidad que enuncia. | Como algo establecido, que cambia solo mediante otra declaración del rol que tiene autoridad sobre él. | Una decisión registrada, un requisito aprobado, una norma aprobada. |

---

## 5. Rol

El rol es el emisor de un artefacto. Cada rol tiene su foco, es decir, aquello que atiende, y la autoridad sobre lo que origina. Cada rol requiere artefactos y provee otros. Cada dominio define su propio conjunto de roles. Usar los roles es opcional (sección 6, Obligatoriedad); lo que establece la subsección Agentes que ejercen un rol, que el agente propone y una persona decide, rige también sin ellos.

### Rol y actor

El **actor** es el participante concreto: una persona o un agente. El **rol** es lo que el actor ejerce. Un actor puede ejercer varios roles, y un rol puede ser ejercido por varios actores. Los roles actúan en una misma conversación: cada aporte se reconoce por el rol desde el que se hace, sea cual sea el actor que lo hace.

### Autoridad

El rol da autoridad a lo que origina. Un bloque declarativo cambia solo mediante otra declaración del rol que tiene autoridad sobre él. Junto con la función textual, la autoridad indica a quien recibe un artefacto qué puede tomar como restricción y quién puede modificarla.

Cuando dos roles declaran contenidos incompatibles, resuelve el rol que tiene autoridad sobre ambos. Si ninguno la tiene, la cuestión se escala a quien la tenga en la organización. La resolución queda registrada como una nueva declaración.

### Agentes que ejercen un rol

Este marco propone que, cuando un agente ejerce un rol, **el agente propone y una persona decide**. El agente aporta bloques de cualquier configuración y función desde ese rol; los bloques declarativos que propone adquieren autoridad cuando una persona con autoridad sobre ese rol los aprueba. Esa persona puede delegar explícitamente en el agente ciertos tipos de decisiones, y la delegación es a su vez una declaración. Cada organización puede definir otra forma de asignar autoridad a los agentes; esta es la que adopta el marco.

### Mejora

El conocimiento sobre un sistema se construye de forma iterativa e incremental: el trabajo produce conocimiento, y los artefactos lo comunican. Por eso los artefactos, los roles y el propio marco evolucionan con el uso. Lo que falta se escribe ahora como primera versión, y el uso la corrige.

La mejora ocurre en dos niveles:

- **Cada rol mejora lo que origina.** Es un proceso que ejerce cada rol, porque tiene autoridad sobre sus artefactos.
- **El rol [Gestión del marco](roles/framework-management.md) mejora el marco:** sus fichas, sus roles, sus skills y la aplicación del marco a cada dominio. Es un rol de todo dominio que aplica el marco. Mantiene el marco genérico: un proyecto donde se aplica aporta requisitos, y sus particularidades quedan en ese proyecto. Toma como referencia el *Process Engineer* de la disciplina *Environment* de RUP, el proceso de gestión del modelo de ciclo de vida de ISO/IEC/IEEE 12207 y la práctica de mejora continua de ITIL 4.

Cada señal llega al rol que la resuelve:

| Señal | Llega a |
|---|---|
| La persona corrige al agente porque un artefacto falta, es ambiguo o está mal. | El rol que provee el artefacto |
| El agente no encuentra lo que necesita, o le pregunta a la persona algo que debería estar escrito. | El rol que provee el artefacto |
| Dos artefactos se contradicen, o un artefacto contradice al sistema. | Los roles que proveen esos artefactos |
| Una validación automática falla. | El rol que provee el artefacto |
| Otro rol revisa un artefacto y encuentra un problema. | El rol que provee el artefacto |
| Se decide algo que deja desactualizados otros artefactos. | Los roles que proveen esos artefactos |
| El sistema cambia y un artefacto deja de describirlo. | El rol que provee el artefacto |
| Un AnálisisIncidente deja acciones sobre artefactos. | Los roles que proveen esos artefactos |
| La misma señal se repite en varios artefactos o proyectos: el problema está en la ficha, el rol o la skill. | Gestión del marco |
| Algo producido no encaja en ninguna ficha: falta un tipo de artefacto. | Gestión del marco |
| Un agente guarda en su memoria privada algo que es un principio del marco. | Gestión del marco |
| Cambia una referencia externa, como una norma o un estándar. | Gestión del marco |
| Pasa el plazo de la revisión periódica, para lo que ninguna señal disparó. | Cada rol y Gestión del marco |

La señal se resuelve con un arreglo directo, registrado en el ciclo de vida del artefacto, cuando lo que falta o está mal es evidente y no cambia nada que otro use. Se resuelve con una Cuestión cuando hay que elegir entre alternativas o cuando el cambio afecta a otros roles o a otros sistemas.

Una señal que un rol encuentra en un artefacto que provee otro rol, y que no se resuelve en el momento, pasa a ser una cuestión o una tarea; en los proyectos que usan señales, que son opcionales, se registra como una Señal (`signals/S-NNN-titulo.md`, ficha en `artifacts/Signal.md`), un issue dirigido al rol que provee el artefacto: su tipo de la tabla anterior, el artefacto y el bloque, lo observado, quién la encontró y en qué tarea. El rol que la encuentra no cambia el artefacto de otro rol, y la tarea que la necesita la espera. El rol que la resuelve elige un arreglo directo, una tarea propia, una Cuestión o un descarte con su motivo, y la resolución queda en la señal. Las señales se conservan después de resolverse: Gestión del marco cuenta las que se repiten por tipo, tipo de artefacto y rol, y una repetición es la señal de que el problema está en una ficha, un rol o una skill. Cada rol consulta sus tareas y sus señales cuando empieza su trabajo; los avisos (un chat, un correo, la herramienta de issues) pueden agregarse más adelante como un lector más de las mismas señales. Las tareas y las señales se asignan a un rol, con el nombre que le da el dominio, y, cuando la organización asigna a alguien, a una persona; el proyecto declara quién ejerce cada rol. La skill signal-log registra, lista, cuenta y chequea señales.

Lo que se aprende en una conversación se escribe en el artefacto que corresponde. La memoria privada de un agente la consulta solo ese agente; el artefacto lo recibe cualquier actor.

### Incorporación de artefactos existentes

Un sistema suele tener artefactos que no se confeccionaron según el marco: documentos de requisitos, especificaciones, páginas de una wiki, diagramas o guías. Se incorporan en cuatro pasos, con el mismo análisis de lo que hay que usa la EspecificaciónImplementación:

1. **Clasificación.** Cada artefacto se asigna al tipo del marco que le corresponde. Un artefacto que mezcla tipos se reparte por bloques entre varios tipos.
2. **Evaluación contra la ficha.** Cada bloque de la ficha queda resuelto, resuelto en otro formato, faltante o no vigente. También se clasifica cada parte del artefacto: entra en un bloque de esa ficha, corresponde a la ficha de otro tipo, es un dato de vigencia o autoría, o es propia del formato. La parte que alguien necesita para actuar y que no entra en ninguna de esas clases es una señal para Gestión del marco, así nada se pierde en silencio.
3. **Decisión.** El artefacto que cumple se incorpora tal cual, con su identificador. El que cumple en otro formato queda donde está, con una correspondencia en el CatálogoArtefactos que dice dónde está cada bloque, o se migra al soporte del marco cuando conviene. El que cumple en parte se incorpora con sus faltantes listados. El que no encaja en ninguna ficha se usa como fuente para redactar los artefactos del marco y es una señal para Gestión del marco. El que no está vigente queda como obsoleto.
4. **Autoridad.** Lo declarativo que ya estaba aprobado fuera del marco lo confirma una persona con autoridad sobre el rol, que puede hacerlo en bloque.

Cada incorporación queda en un InformeIncorporación (`docs/intake/INT-NN-scope.md`, ficha en `artifacts/IntakeReport.md`), un registro con el alcance revisado, la evaluación de cada bloque, la decisión sobre cada artefacto con su motivo y las confirmaciones, con quién confirmó y cuándo. El CatálogoArtefactos registra cada artefacto incorporado con su fuente original, con su versión o fecha, y el informe que lo trajo.

Cada rol incorpora los artefactos que provee. La skill artifact-intake realiza el proceso. Esta subsección surge de las cuestiones C-029 (`questions/C-029-como-se-incorporan-los-artefactos-que-existen-y-no.md`) y C-070 (`questions/C-070-que-afirma-el-marco-de-las-partes-de-un-artefacto.md`).

### Pedidos

El trabajo empieza de distintas maneras: alguien pide una capacidad, un cambio o una corrección, se evalúa una idea o una nota, o algo falla. Por omisión, su origen se escribe en la cuestión o en la tarea que abre. Cuando los pedidos llegan con archivos de distinto formato, como un mail, un documento, una planilla, la grabación de una reunión, una maqueta o una norma, y hay que conservarlos y poder rastrearlos, el proyecto puede usar un artefacto opcional, el Pedido (`requests/REQ-NNN-titulo/`, ficha en `artifacts/Request.md`), que provee Análisis:

- **Llegada.** La persona deja los archivos en `requests/inbox/` o le da sus rutas a un agente. Un script asigna el identificador, así nadie numera a mano, y guarda los originales sin editar, con su hash. Se acepta cualquier formato: un comprimido se extrae y cada archivo sigue la regla de su formato, y un original que no conviene copiar (demasiado grande, con datos que no deben copiarse o que vive en otro sistema) se registra por referencia, con su ubicación y su hash.
- **Disparador.** Lo que hay en la bandeja y cada pedido en estado recibido están pendientes. El disparador está en los archivos y no en una herramienta, así funciona con cualquier agente: las instrucciones del proyecto para agentes (AGENTS.md o equivalente) mandan mirarlos al empezar una sesión, y el chequeo de los pedidos los informa.
- **Transcripción.** Cada original que no es texto plano tiene al lado una transcripción, con el hash del original, el método y su fidelidad: exacta cuando la convirtió una herramienta, interpretada cuando la describió o resumió un modelo o una persona, no leída cuando nadie pudo leerlo. Lo que un agente interpretó queda escrito, así otro agente sin esa capacidad lee el mismo texto. Una persona revisa la transcripción interpretada antes de que un requisito la cite.
- **Análisis.** Cada original es parte del pedido, un artefacto del sistema hecho fuera del marco, que pasa por la incorporación de artefactos existentes, o una fuente externa. Los artefactos que se derivan del pedido lo citan en su origen, y el pedido los lista en su resultado.

La skill request-intake realiza el proceso. Esta subsección surge de la cuestión C-061 (`questions/C-061-como-entra-al-marco-un-pedido-que-llega-con-archiv.md`).

### Fuentes externas

Un artefacto externo tiene otro dueño: una política de la organización, una norma, un artefacto de otro sistema. El agente propone tratarlo como externo cuando tiene otro dueño, aunque se pueda modificar; lo decide la persona. Un artefacto externo se referencia y no se incorpora:

- **Registro.** Figura en el bloque Fuentes externas del CatálogoArtefactos, con su identificador EXT-NN, su dueño, su ubicación, el hash de su contenido, la fecha de la consulta, su verificación y los artefactos propios que se apoyan en él. Cada artefacto propio cita por identificador las fuentes externas que usa.
- **Uso.** Lo que impone se transcribe a artefactos propios —un RequisitoNoFuncional, una LógicaDecisión, una regla de la GuíaBuenasPrácticas— con su origen, y lo que se verifica es lo propio; lo que explica se cita desde los bloques que se apoyan en él. Por omisión se referencia; se copia una versión fija solo si la fuente puede desaparecer o su acceso está restringido, como copia de solo lectura con su origen.
- **Verificación.** Antes de usar una fuente se recalcula el hash de su contenido. Un hash distinto significa revisar, no que la fuente sea inválida: se avisa a los roles cuyos artefactos se apoyan en ella. Si no hay acceso y hace falta verificarla, se avisa a la persona, que provee el acceso o una copia, cuyo hash pasa a ser el de referencia. La persona puede decidir que una fuente no necesita volver a consultarse y darla por buena; queda registrado quién lo decidió y cuándo, y la verificación la omite.

La skill artifact-catalog mantiene el bloque y su script calcula y compara los hashes. Esta subsección surge de la cuestión C-030 (`questions/C-030-como-se-tratan-los-artefactos-externos-que-el-sist.md`).

### Artefactos sin un rol de origen único

Algunos tipos de artefacto no tienen un rol de origen único. La Especificación reúne lo que proveen varios roles. La Explicación, el Tutorial y el Ejemplo los produce cualquier rol sobre su propio tema.

---

## 6. Atributos de cada artefacto

Cada artefacto tiene cinco atributos que indican cuándo debe existir, a qué está asociado, cómo evoluciona, si quien lo recibe puede actuar a partir de él y en qué soporte se presenta.

### Obligatoriedad

Cada artefacto pertenece a uno de tres grupos:

- **Por omisión:** todo proyecto lo usa, desde el primer cambio. Son pocos, porque cada artefacto cuesta escribirlo, leerlo y mantenerlo: las cuestiones, con cada decisión y su motivo; las tareas; y los casos que verifican el resultado.
- **Condicional:** el cambio lo crea o lo actualiza cuando cumple su condición.
- **Opcional:** pertenece a un catálogo, y un proyecto lo suma cuando un problema real lo pide: alguien no pudo actuar, o algo falló, porque faltaba; o lo pide una persona, un contrato o una norma. El problema se registra en la tarea que suma el artefacto.

Los roles, las señales, los pedidos, la incorporación de artefactos existentes (sección 5) y la prueba del receptor también pertenecen al catálogo. Que algo sea opcional no lo elimina: cada ficha sigue disponible, y un proyecto que ya usa un artefacto lo mantiene al día.

Dentro de un artefacto, cada bloque es obligatorio, condicional u opcional, como dice su ficha.

**Qué produce un cambio.** Un cambio crea o actualiza solo lo que pide su alcance. Todo cambio tiene un piso común: de dónde viene (una cuestión, un pedido, una idea que se evalúa o una falla), escrito en su tarea; las decisiones que se tomaron, con su motivo; y su verificación (al menos un caso, o la comprobación que se hizo cuando no cambia comportamiento). Además del piso, el cambio crea o actualiza los artefactos condicionales cuya condición cumple, actualiza los que el proyecto ya tiene y el cambio toca ([retrieval-and-composition.md](retrieval-and-composition.md), sección 5), y suma uno opcional solo con el problema que lo pide. Quien toma el cambio escribe en la unidad de trabajo cada artefacto que no es del piso, con si se crea o se actualiza y el motivo, para que una persona pueda revisarlo. La aplicación del marco a cada dominio dice qué artefactos hay en cada grupo.

**Datos personales o sensibles.** Cuando un cambio recoge, guarda, muestra o envía datos personales o sensibles, el agente lo avisa sin que se lo pidan y propone cómo tratarlos, antes de hacerlo. Una falla con estos datos no se puede deshacer, así que esto no espera a que el problema aparezca.

- **Tratamiento.** La tarea registra qué datos no hace falta pedir, quién accede a ellos, cómo se protegen al guardarlos y al enviarlos, cuánto se conservan y cómo se borran. Los datos reales no van a pruebas, registros del sistema ni servicios externos.
- **Regulación.** Cuando una norma obliga, o puede obligar, el agente lo dice en un mensaje aparte y claro: qué datos son, qué norma es, qué exige, qué le falta al cambio para cumplirla y quién tiene que confirmarlo. Cita la fuente que consultó y separa lo que comprobó de lo que supone. Cuando no sabe en qué país o sector se usa el sistema, lo pregunta.
- **Decisión.** Decide la persona; el agente avisa y no impide. Cuando la persona decide no seguir algo de lo avisado, queda registrado con su motivo.

El aviso ayuda y tiene un límite: el agente puede no reconocer un dato o no conocer una norma, y no reemplaza a quien responde por el cumplimiento.

**Regulaciones del sistema.** Una norma puede condicionar todo el sistema, y no todas dependen de los datos personales. Al empezar un proyecto, o cuando uno que ya existe adopta el marco, el agente abre la cuestión "¿Qué regulaciones tiene que considerar este sistema?" y la resuelve con la persona antes del primer cambio que dependa de la respuesta.

- **Preguntas.** El agente pregunta hechos, no normas, en un solo mensaje: en qué países están quienes usan el sistema y quien lo opera; de qué sector es; qué datos de personas trata, y si hay menores, salud, pagos o biometría; si cobra, factura o guarda comprobantes; si decide algo sobre personas de forma automática; y si un cliente, un contrato o un organismo público impone condiciones. "No sé" es una respuesta válida y queda registrada.
- **Búsqueda.** Con las respuestas busca en fuentes oficiales y presenta una lista corta: cada norma, por qué aplicaría, qué le exige al sistema, la fuente con la fecha en que se consultó, y si está comprobada o es una suposición.
- **Confirmación.** La persona decide cuáles se consideran; la cuestión registra quién tiene que confirmarlo cuando hace falta conocimiento legal, y el motivo de cada una que se descarta. Cuando no aplica ninguna, también se registra.
- **Uso.** Cada exigencia aceptada pasa a una tarea y, cuando se puede verificar, a un caso. Los avisos sobre datos personales o sensibles parten de esta lista.
- **Revisión.** Cuando cambia una respuesta, como un país nuevo, otro tipo de dato o empezar a cobrar, o cuando cambia una norma, una cuestión nueva reemplaza la parte que ya no vale. Cuando un cambio necesita la respuesta y la cuestión no existe, el agente pregunta en ese momento.

El agente avisa y no impide: un proyecto personal o de prueba puede resolverla en una línea. La lista ayuda a no quebrantar una norma por desconocerla; no garantiza el cumplimiento, porque la búsqueda puede omitir una norma o encontrar una versión vieja.

### Alcance

- **Unidad de trabajo:** el artefacto describe una parte acotada del trabajo, como una funcionalidad o un cambio. Tiene un principio y un fin.
- **Sistema:** el artefacto describe el sistema completo y crece con cada unidad de trabajo.
- **Evento:** el artefacto registra algo que ocurrió. Se suma a una colección y conserva su contenido. Corresponde a lo que ISO/IEC/IEEE 15289 llama registro (*record*), frente a los ítems de información que se mantienen actualizados.

### Ciclo de vida

- **Se integra:** el artefacto de una unidad de trabajo, al entregarse, pasa a formar parte del artefacto de sistema correspondiente.
- **Acumulativo:** el artefacto de sistema se actualiza con cada entrega y refleja siempre el estado vigente. Puede tener versiones: cada versión nueva se elabora aparte y termina de una de dos maneras. **Reemplaza** a la vigente: conserva el identificador y, al entregarse, pasa a ser la versión vigente, y la anterior se vuelve obsoleta. O **convive** con la vigente: pasa a ser otro artefacto, con identificador propio y la relación evoluciona de hacia el original, y los dos son vigentes, cada uno con su ciclo de vida. Dos versiones vigentes nunca comparten identificador, porque quien referencia el artefacto debe saber a cuál se refiere. Cyrille Martraire trata este caso en *Living Documentation* (2019).
- **Por estados:** el artefacto de un evento atraviesa estados propios. Un cambio de contenido se expresa con un artefacto nuevo que reemplaza al anterior.

### Vigencia

Un artefacto es **vigente** cuando quien lo recibe puede actuar a partir de él. A diferencia de los demás atributos, que se definen para cada tipo de artefacto, la vigencia es propia de cada artefacto concreto y cambia con el tiempo.

**Estados.** Un artefacto atraviesa estos estados:

- **Propuesto:** está en elaboración o a la espera de aprobación.
- **Vigente:** es la versión en uso.
- **Obsoleto:** sigue disponible durante un período de transición, hasta su fecha de retiro, y quien depende de él debe pasar a su reemplazo.
- **Retirado:** cumplió su fecha de retiro.

Una versión nueva convive con la vigente mientras está propuesta. Cada versión indica la versión de la que proviene. Una versión propuesta declara su estado y vive aparte de la vigente: lo que se publica, se genera o se entrega a un receptor para actuar se arma solo con versiones vigentes, y una versión propuesta se muestra solo rotulada como tal, por ejemplo para revisarla.

**Vigencia y ramas.** Cuando los artefactos viven en un control de versiones con ramas, vigente es lo integrado en la rama de entrega que define la estrategia de ramas del proyecto. Cada evolución pertenece a una unidad de trabajo, y es la unidad, no el artefacto, la que registra en qué rama vive: una nueva, según la estrategia, cuando no tiene, o la que ya tiene. Incluir una evolución en una rama creada para otra unidad de trabajo cambia lo que se entrega junto: lo decide el rol con autoridad sobre las entregas, y la unidad de trabajo que se incorpora registra la rama y el motivo. Dentro de una rama de trabajo la versión nueva sigue propuesta. Una versión que reemplaza pasa a vigente al integrarse en la rama de entrega; una que convive es otro artefacto en la misma línea de versiones. El contexto para actuar en una rama de trabajo incluye la versión propuesta como objetivo del trabajo, rotulada como propuesta, nunca como vigente. Las ramas de mantenimiento de versiones entregadas del sistema no son evoluciones de un artefacto: cada una tiene su propio conjunto de artefactos vigentes.

**Datos de la obsolescencia.** Un artefacto obsoleto indica:

- desde cuándo es obsoleto;
- su fecha de retiro, hasta la que todavía puede usarse;
- su reemplazo, referenciado por identificador y nunca por texto, o la declaración explícita de que no tiene reemplazo;
- una nota que indica qué hacer mientras tanto. Es un bloque apelativo dirigido a quien todavía depende del artefacto.

**Obsolescencia de una parte.** En un artefacto que consumen otros sistemas, como una API o un RecursoCompartido, un elemento puede volverse obsoleto mientras el artefacto sigue vigente: una operación, un mensaje, un campo, un recurso. El elemento lleva los mismos datos de la obsolescencia, en el soporte cuando el formato lo permite, y se quita recién cuando se cumple su fecha de retiro.

**Causas.** Un artefacto pierde vigencia por:

| Causa | Cómo se expresa |
|---|---|
| **Reemplazo** por una versión nueva o por otro artefacto | Obsoleto, con su reemplazo |
| **Integración** en otro artefacto, como la unidad de trabajo que se integra al artefacto de sistema | Obsoleto, con el artefacto que lo integró como reemplazo |
| **Retiro** de todo lo que describe, como una interfaz que se da de baja | Obsoleto, con fecha de retiro; retirado al cumplirse |
| **Vencimiento** de un plazo, como un acuerdo o una excepción temporal | Fecha de retiro, conocida desde el inicio; retirado al cumplirse, sin período de transición |
| **Falta de receptor**: ningún receptor lo necesita para actuar | Obsoleto, sin reemplazo y con nota |

**Orígenes.** La obsolescencia tiene dos orígenes:

- **Declarada:** la decide el rol que tiene autoridad sobre el artefacto. Es una declaración (sección 4).
- **Detectada:** surge al verificar el artefacto contra su fuente, cuando lo que describe ya no aparece en ella. El artefacto queda marcado con la fecha de detección, deja de usarse para producir otros artefactos y recupera su vigencia si lo que describe vuelve a aparecer.

**Revisión de lo relacionado.** Cuando un artefacto o una parte de él se vuelve obsoleto, declarado o detectado, se revisa todo lo que se relaciona con él: lo que lo referencia, de forma transitiva, y los consumidores que lo usan (análisis de impacto, [retrieval-and-composition.md](retrieval-and-composition.md), sección 5). Cada artefacto relacionado pasa al reemplazo, se corrige o conserva la referencia declarando que la lee como historia.

**Vigencia por necesidad.** Un artefacto obsoleto o retirado pierde vigencia para resolver una tarea, para consultar y para conocer los límites, y la conserva para entender y para conocer lo sucedido. Una decisión reemplazada sigue explicando cómo se llegó a la situación actual.

**Dónde se expresa.** La vigencia se expresa en el propio soporte del artefacto, con el mecanismo que ese soporte ofrece. Cuando el soporte no ofrece un mecanismo, la expresa el CatálogoArtefactos. El CatálogoArtefactos muestra la vigencia de cada artefacto, para que un agente distinga lo que puede usar para actuar de lo que puede leer como historia.

**Consistencia.** La información de vigencia se verifica automáticamente: fechas de retiro cumplidas en artefactos que siguen en uso, artefactos obsoletos sin fecha de retiro o sin reemplazo declarado, reemplazos que ya no existen y fechas con formato inválido.

**Desactualización.** Un artefacto desactualizado es un artefacto cuyo contenido dejó de coincidir con el sistema. Se corrige; la obsolescencia queda para los casos de la tabla de causas. Cuando se retira una parte de lo que describe un artefacto, como una funcionalidad dentro de una guía de referencia, el artefacto se desactualiza y se corrige quitando esa parte; en un artefacto que consumen otros sistemas, la parte pasa antes por la obsolescencia. Cuando se retira todo lo que describe, el artefacto se vuelve obsoleto. La desactualización se detecta con la verificación, que tiene tres niveles:

- **Automática:** pruebas ejecutables, contratos validados contra el sistema, scripts.
- **Por revisión con disparador:** el artefacto se revisa al entregar una unidad de trabajo o ante un cambio determinado, entre ellos que se vuelva obsoleto un artefacto o una parte con la que se relaciona.
- **Sin verificación definida:** el artefacto pasa a opcional, según el principio de suficiencia.

Los artefactos de alcance evento registran algo que ocurrió y conservan su contenido; la desactualización aplica a los de alcance unidad de trabajo y sistema.

### Suficiencia

El marco sigue un principio de **artefactos mínimos suficientes**: un artefacto existe cuando algún receptor lo necesita para actuar, y se mantiene mientras pueda verificarse que su contenido coincide con el sistema. Un artefacto sin verificación definida pasa a opcional, y deja de existir cuando ningún receptor lo necesita. Un artefacto que no se verifica pierde exactitud con el tiempo y engaña a quien lo lee, sobre todo a un agente. Martraire (*Living Documentation*) plantea este criterio: el conocimiento que se mantiene es el que se verifica, preferentemente de forma automática, contra el sistema.

La obligatoriedad aplica este principio: un artefacto condicional existe cuando se cumple su condición, y uno opcional, cuando un problema real lo pidió.

### Prueba del receptor

Los criterios de aceptación de una ficha comprueban cada bloque por separado. La **prueba del receptor** comprueba el artefacto entero contra el propósito que lo hace existir: que cada rol que lo requiere pueda actuar con él.

- **Cuándo.** Cuando un artefacto con ciclo de vida por estados pasa al estado en que queda aceptado, y en la revisión disparada de un artefacto acumulativo, en los proyectos que usan la prueba, que es opcional. La aplicación del marco a cada dominio dice qué tipos de artefacto la llevan.
- **Quién.** Por cada rol que lo requiere según la ficha, un actor de ese rol que no redactó el artefacto. Un agente recibe solo el artefacto y el contexto que dan sus referencias (sección 7), para que no complete con la conversación lo que el artefacto deja sin decir.
- **Qué responde.** Qué haría con el artefacto y qué le falta para hacerlo, cada falta con su bloque. Un plan concreto, en lugar de un sí o un no, muestra qué entendió el receptor.
- **Resultado.** Cada falta la corrige el rol que provee el artefacto o se convierte en una cuestión. El artefacto registra la fecha de la prueba y los roles que no encontraron faltas abiertas. La prueba informa la aceptación y no la reemplaza: la persona con autoridad ve el resultado y decide, y puede aceptar con faltas abiertas.
- **Una persona como receptor.** Un agente aproxima a una persona que lee el artefacto por primera vez. Cuando los receptores son solo personas, la prueba la hace una persona, o el registro dice que no se hizo.

Un cambio en el artefacto después de la prueba la deja desactualizada; se repite antes de la próxima aceptación.

### Soporte

Cada artefacto privilegia uno o más soportes, de acuerdo con su configuración textual, sus técnicas y sus receptores. Para un agente, se privilegian los soportes estructurados y legibles por máquina: especificaciones formales, modelos en formatos de intercambio y scripts ejecutables.

Cada soporte ofrece capacidades: ser legible por máquina, validarse, ejecutarse, navegarse. Un cambio de soporte que conserva el propósito es legítimo cuando conserva o amplía las capacidades que sus receptores necesitan, como un instructivo complejo que pasa de texto a BPMN. Un cambio que las reduce degrada el artefacto, como un contrato legible por máquina copiado en un documento de texto, que pierde la validación y la verificación contra el sistema.

Cada artefacto tiene un **soporte fuente**. Los demás soportes se **derivan** de él: se generan a partir de la fuente, para que no se desactualicen por separado. Una copia en otro soporte es una causa frecuente de desactualización. Cuando la necesidad del receptor es otra, corresponde otro tipo de artefacto, como una Explicación de una interfaz, que es un artefacto distinto de la especificación de esa interfaz.

### Estructura y formato

Muchos soportes tienen un formato con estructura propia, definida por su autor: una especificación de interfaz, una colección de pruebas de una herramienta, la descripción de una herramienta para agentes. Un mismo tipo de artefacto puede tener soportes con formatos distintos, como dos herramientas de prueba de interfaces que cubren el mismo propósito.

Los bloques de un tipo de artefacto son **bloques lógicos**: expresan qué contiene el artefacto, con independencia del formato. Cada formato los representa con sus propios elementos. Cuando el soporte tiene un formato con estructura propia, el artefacto conserva esa estructura, y la ficha del tipo de artefacto establece la correspondencia entre sus bloques lógicos y los elementos de cada formato. Esa correspondencia permite clasificar, verificar y recuperar los bloques de cualquier formato.

### Artefactos generados

Un artefacto puede **redactarse** o **generarse** a partir de una fuente mediante una herramienta, como el esqueleto de un componente o las pruebas que se generan desde una especificación de interfaz. Un artefacto generado es un soporte derivado de su fuente:

- Su estructura la define la herramienta que lo genera.
- Su vigencia es la de su fuente: se regenera cuando la fuente cambia.
- Lo que se agrega a mano se mantiene en unidades separadas de lo generado, que lo extienden, para que la regeneración lo conserve. Es el patrón *Generation Gap* (John Vlissides, 1996).

---

## 7. Recuperación

Los artefactos alimentan una base de recuperación, que permite a personas y agentes obtener el contenido que necesitan para cada tarea. El marco aporta a la recuperación estos principios:

- **El bloque es la unidad de recuperación.** Cada bloque tiene una sola configuración y una sola función, de modo que cada unidad indexada representa una sola cosa.
- **Las clasificaciones del marco son metadatos.** Tipo de artefacto, configuración, función, técnica, rol de origen, necesidad y vigencia permiten filtrar la búsqueda. Una consulta para actuar recupera bloques vigentes; una consulta para entender o para conocer lo sucedido incluye también los obsoletos.
- **Cada bloque lleva su contexto.** El bloque se indexa con la identificación del artefacto y del sistema al que pertenece.
- **Los soportes no textuales se indexan a partir de un soporte derivado.** Un diagrama o una tabla de decisión se indexan mediante una descripción textual generada a partir de la fuente, y el resultado remite a la fuente.
- **Las relaciones del marco forman un grafo.** Reemplazo, composición, rol de origen y lo que cada rol requiere y provee se recorren como relaciones, además de buscarse por similitud.
- **El índice hereda la vigencia.** Un cambio de estado o una corrección de un artefacto se reflejan en el índice.
- **La recuperación compone artefactos.** A partir de la estructura de bloques que define cada tipo de artefacto, la recuperación arma artefactos a pedido. Un artefacto compuesto así es un soporte derivado de los bloques que reúne.

El desarrollo de estos principios está en [Recuperación y composición de artefactos](retrieval-and-composition.md).

---

## Antecedentes

Cada eje del marco tiene antecedentes reconocidos. El marco los integra en una sola cadena, desde el receptor hasta el soporte.

| Antecedente | Eje relacionado | Aporte |
|---|---|---|
| **Modelo de la comunicación** (Roman Jakobson, 1960) | Modelo de comunicación | Seis elementos de la comunicación (emisor, receptor, mensaje, código, canal y contexto), cada uno con su función del lenguaje. |
| **Divio / Diátaxis** (Daniele Procida) | Propósito | Cuatro tipos de artefacto según la necesidad de quien lee: aprender, resolver una tarea, consultar y entender. |
| ***The New SDLC With Vibe Coding*** (Google, 2026) | Receptor y propósito | Seis tipos de contexto para un agente: instrucciones, conocimiento, memoria, ejemplos, herramientas y guardarraíles. |
| **AGENTS.md** y **llms.txt** | Receptor y propósito | Convenciones para orientar a un agente sobre el contenido de un proyecto o de un sitio. |
| **Tipología textual** (Egon Werlich, 1975) | Configuración textual | Cinco formas de organizar un texto: narración, descripción, exposición, argumentación e instrucción. |
| **Information Mapping** (Robert E. Horn, 1969) | Configuración textual, bloque y técnica | Siete tipos de información (procedimiento, proceso, concepto, principio, hecho, estructura y clasificación), cada uno con su forma de presentación, organizados en bloques. Establece que los tipos de información se presentan por separado. |
| **DITA** (OASIS) | Propósito, bloque, composición y soporte | Tópicos tipados (concepto, tarea, referencia), mapas que los reúnen y especialización de tipos, basados en Information Mapping, como estándar para contenido técnico. Sus tópicos se escriben en XML, un soporte legible por máquina. |
| **Funciones textuales** (Klaus Brinker, 1985) | Función textual | Cinco funciones según el efecto del texto en quien lo recibe: informativa, apelativa, obligativa, de contacto y declarativa. |
| **ISO 9000:2015** | Configuración textual | Definiciones de proceso y procedimiento. |
| **ISO/IEC/IEEE 42010** | Receptor, artefacto, bloque y técnica | Vocabulario de la descripción de arquitectura: interesados, inquietudes, puntos de vista, vistas, modelos y tipos de modelo. Su estructura se corresponde con la del marco. |
| **ISO/IEC/IEEE 15289** | Alcance | Distinción entre registros e ítems de información que se mantienen actualizados. |
| **Generación aumentada por recuperación** (Lewis et al., 2020) | Recuperación | Un modelo genera su respuesta a partir del contenido recuperado de una base de conocimiento. |
| ***Living Documentation*** (Cyrille Martraire, 2019) | Ciclo de vida | Prácticas para mantener vigentes los artefactos que evolucionan con el sistema. |

### Correspondencia con ISO/IEC/IEEE 42010

| ISO/IEC/IEEE 42010 | En el marco |
|---|---|
| Interesado (*stakeholder*) | Receptor |
| Inquietud (*concern*) | Necesidad del receptor |
| Punto de vista (*viewpoint*) | Tipo de artefacto por propósito, que fija la configuración predominante y las técnicas habituales |
| Vista (*view*) | Artefacto |
| Modelo (*model*) | Bloque |
| Tipo de modelo (*model kind*) | Técnica |

Así como un punto de vista prescribe los tipos de modelo con los que se construye una vista, un tipo de artefacto fija la configuración predominante y las técnicas habituales con las que se construyen sus bloques. Cada bloque puede tener otra configuración y otra técnica, según su contenido. La terminología corresponde a la edición 2011 de la norma.

### Correspondencia con DITA

| DITA | En el marco |
|---|---|
| Tópico (*topic*) | Artefacto simple |
| Elementos del tópico (pasos, secciones) | Bloques |
| Mapa (*map*) | Artefacto compuesto |
| Especialización (*specialization*) | Tipo concreto que especializa un tipo general, como LógicaDecisión respecto de GuíaReferencia |
| Tarea (*task*) | GuíaPráctica, con configuración Instructivo |
| Referencia (*reference*) | GuíaReferencia, con configuración Descriptiva |
| Concepto (*concept*) | Bloques expositivos, que definen y explican qué es algo; abarca también la Explicación cuando argumenta |

### Correspondencia con Information Mapping

| Configuración textual | Tipos de información de Horn |
|---|---|
| Narrativa | Proceso: serie de eventos o etapas que ocurre en el tiempo y tiene un resultado. |
| Descriptiva | Estructura (algo que tiene partes o límites) y Hecho (enunciado que se da por cierto). |
| Expositiva | Concepto (grupo de cosas que comparten atributos) y Clasificación. |
| Argumentativa | El marco la incorpora a partir de Werlich; los tipos de Horn cubren las otras cuatro configuraciones. |
| Instructivo | Procedimiento: pasos que una persona realiza para completar una tarea. |

La correspondencia es aproximada: un Hecho, por ejemplo, también aparece en bloques expositivos o argumentativos. El Principio de Horn corresponde a la función apelativa (sección 4), que se combina con cualquier configuración.

---

## Referencias

- Roman Jakobson, "Linguistics and Poetics", en Thomas A. Sebeok (ed.), *Style in Language*, MIT Press, 1960.
- Divio, *The documentation system*: <https://documentation.divio.com/structure/>
- Daniele Procida, *Diátaxis*: <https://diataxis.fr/>
- Addy Osmani, Shubham Saboo y Sokratis Kartakis, *The New SDLC With Vibe Coding*, Google, 2026. Resumen de los autores: <https://addyosmani.com/blog/new-sdlc-vibe-coding/>
- *AGENTS.md*: <https://agents.md/>
- *llms.txt*: <https://llmstxt.org/>
- Egon Werlich, *Typologie der Texte*, 1975.
- Robert E. Horn, Elizabeth H. Nicol, Joel C. Kleinman et al., *Information Mapping for Learning and Reference*, 1969.
- OASIS, *Darwin Information Typing Architecture (DITA)*: <https://docs.oasis-open.org/dita/>
- Klaus Brinker, *Linguistische Textanalyse. Eine Einführung in Grundbegriffe und Methoden*, 1985.
- ISO 9000:2015, *Quality management systems — Fundamentals and vocabulary*.
- ISO/IEC/IEEE 12207:2017, *Systems and software engineering — Software life cycle processes*.
- Philippe Kruchten, *The Rational Unified Process: An Introduction*, 3.ª ed., Addison-Wesley, 2003.
- AXELOS, *ITIL 4: Foundation*, 2019.
- ISO/IEC/IEEE 42010, *Software, systems and enterprise — Architecture description*.
- ISO/IEC/IEEE 15289, *Systems and software engineering — Content of life-cycle information items (documentation)*.
- Cyrille Martraire, *Living Documentation: Continuous Knowledge Sharing by Design*, Addison-Wesley, 2019.
- Patrick Lewis et al., "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks", *NeurIPS*, 2020.
- Aristóteles, *Tópicos*.
- John Vlissides, "Generation Gap", *C++ Report*, 1996.
- Joseph D. Novak y Alberto J. Cañas, *The Theory Underlying Concept Maps and How to Construct and Use Them*, 2008.
- OMG, *Business Process Model and Notation (BPMN) 2.0*: <https://www.omg.org/spec/BPMN/>
- OMG, *Decision Model and Notation (DMN)*: <https://www.omg.org/spec/DMN/>
- OMG, *Unified Modeling Language (UML)*: <https://www.omg.org/spec/UML/>
