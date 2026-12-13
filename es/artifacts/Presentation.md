<!-- source: artifacts/Presentation.md | source-hash: sha256:46d2c1eebb7f3584490e54925ca65b6215b03a18e3615f3e7dd4900fead666f8 -->
# Presentación

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | Explicación |
| **Composición** | Simple |
| **Necesidad** | Entender: para qué sirve el sistema y si le sirve a quien lo lee, y cómo empezar |
| **Receptores** | Persona que no conoce el sistema; un agente al que le preguntan por él |
| **Rol que lo provee** | Análisis |
| **Roles que lo requieren** | Cualquier persona que llega al sistema: un posible usuario, alguien nuevo en el equipo, quien decide adoptarlo |
| **Configuración predominante** | Expositiva |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Condicional: el sistema lo usan o lo adoptan personas que no lo construyeron |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. Se revisa con cada versión que agrega, cambia o quita una capacidad. |
| **Soporte** | Markdown, el archivo `README.md` en la raíz del repositorio del sistema, que el servicio de alojamiento muestra al entrar |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado a partir de los RequisitoFuncional, la GuíaDeUso y el Diccionario |

## Descripción

La Presentación le cuenta a una persona que no sabe nada del sistema qué problema resuelve, cómo se ve en uso, qué puede hacer con él, qué no hace y cómo empezar. Es la entrada al sistema: quien la lee decide si el sistema le sirve, y después va a las guías y a la referencia.

Habla en los términos de la situación de quien lee, no en los del mecanismo. El mecanismo va al final, como referencia, o en los artefactos que lo explican. Para un agente, la entrada es otra: la descripción de una Skill, o el CatálogoArtefactos en forma de AGENTS.md; la Presentación y esa entrada nombran las mismas capacidades.

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Nombre y resumen** | El nombre del sistema y una oración con para qué sirve. | Descriptiva | Informativa | Título y enunciado | Obligatorio |
| **Problema** | La situación de quien lee que el sistema resuelve, contada como le pasa. | Narrativa | Informativa | Escenario breve | Obligatorio |
| **Ejemplo** | Un uso breve del sistema, desde lo que la persona dice o hace hasta lo que obtiene. | Narrativa | Informativa | Diálogo o secuencia de pasos con su resultado | Obligatorio |
| **Capacidades** | Lo que la persona puede hacer con el sistema, cada cosa en sus términos. | Descriptiva | Informativa | Lista de acciones | Obligatorio |
| **Límites** | Lo que el sistema no hace, y qué usar para eso cuando otra cosa lo cubre. | Descriptiva | Informativa | Lista | Obligatorio |
| **Cómo empezar** | Lo que hace falta, cómo instalarlo y lo primero que se hace o se dice. | Instructiva | Apelativa | Texto paso a paso con comandos | Obligatorio |
| **Combinaciones** | Otros sistemas con los que trabaja, y lo que suma cada combinación. | Descriptiva | Informativa | Lista | Condicional: el sistema está pensado para trabajar con otros |
| **Referencia** | Comandos, archivos, diseño, versión y licencia, o enlaces a los artefactos que los contienen. | Descriptiva | Informativa | Listas y enlaces | Obligatorio |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Nombre y resumen** | RequisitoFuncional | Una persona que lee solo esta oración sabe si seguir leyendo. |
| **Problema** | RequisitoFuncional (necesidad) | Describe una situación que quien lee reconoce, sin términos del sistema. |
| **Ejemplo** | GuíaDeUso; RequisitoFuncional | Muestra el uso y su resultado en menos de una pantalla; quien lo lee se imagina haciéndolo. |
| **Capacidades** | RequisitoFuncional; Diccionario | Cada capacidad es una acción de la persona, con los términos del Diccionario, y tiene un RequisitoFuncional detrás. |
| **Límites** | RequisitoFuncional (alcance) | Cada límite dice qué deja afuera el sistema, para que quien lee no lo espere. |
| **Cómo empezar** | GuíaDeUso | Quien lo sigue llega al resultado del Ejemplo. |
| **Combinaciones** | RequisitoFuncional | Cada combinación nombra el otro sistema y lo que gana quien usa los dos. |
| **Referencia** | El resto del ensamble de conocimiento | Cada enlace lleva a un artefacto que existe. |

## Reglas propias

- **Quien lee no sabe nada.** Cada término del sistema se explica la primera vez o se reemplaza por las palabras de quien lee.
- **Primero la situación, al final el mecanismo.** Los bloques van en el orden de la ficha; el diseño y la estructura interna van en Referencia.
- **Un ejemplo, real y breve.** Se toma de un uso real, abreviado.
- **Las mismas capacidades en todos lados.** La Presentación, la descripción de la Skill o el AGENTS.md, y la GuíaDeUso nombran las mismas capacidades.
- **Cambia con las capacidades.** Una versión que agrega, cambia o quita una capacidad revisa la Presentación.

## Ejemplo

```markdown
# question-map

Lleva la cuenta de los temas de una conversación larga con un agente de IA, para que puedas cambiar de tema y volver sin perder lo decidido.

## El problema

Estás trabajando con un agente en un proyecto. A mitad de un tema aparece otro, y después otro. Dos días después ya no sabés qué se decidió, qué quedó a medias ni qué esperaba a qué, y el agente tampoco: cada sesión empieza de cero.

## Cómo se ve

> **Vos:** ¿Dónde nos quedamos?
> **Agente:** Dejamos la cuestión del versionado de la API esperando la decisión sobre el método de autenticación, que ya está decidida. ¿Retomamos el versionado?

Cada tema es un archivo en `questions/` con lo decidido y dónde quedó; un mapa muestra cómo se relacionan los temas.

## Qué podés hacer

- Abrir un tema y abrir otro desde él sin perder el primero.
- Retomar donde quedaste, sin recordar nombres ni números.
- Preguntar qué falta.
- Aceptar o descartar las decisiones que propone el agente; solo vos decidís.

## Qué no hace

- No lleva tareas ni avance: eso lo hace task-map.
- No decide: el agente propone y vos aceptás.

## Cómo empezar

1. Copiá la carpeta de la skill en `~/.claude/skills/question-map`.
2. En un proyecto, decile al agente: "Abramos una cuestión sobre cómo versionamos la API".

## Funciona con

- **task-map**: el trabajo que sale de una decisión se vuelve una tarea con su avance.

## Referencia

Comandos, formato de los archivos y diseño: [SKILL.md](SKILL.md). Licencia: MIT para los scripts, CC BY 4.0 para el texto.
```

## Referencias

- Daniele Procida, *Diátaxis*: <https://diataxis.fr/>
- GitHub, *About READMEs*: <https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes>
- Richard Litt y otros, *Standard Readme*: <https://github.com/RichardLitt/standard-readme>
