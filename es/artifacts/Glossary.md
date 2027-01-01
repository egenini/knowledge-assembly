<!-- source: artifacts/Glossary.md | source-hash: sha256:4dd5351f64c0c7aea8dc656f131843e074bfd47cb83877092c143e9f2cb23919 -->
# Diccionario

## Ficha

| Atributo | Valor |
|---|---|
| **Tipo general** | Diccionario |
| **Composición** | Simple |
| **Necesidad** | Consultar |
| **Receptores** | Persona y agente |
| **Rol que lo provee** | Análisis |
| **Roles que lo requieren** | Arquitectura, Diseño, Construcción, QA, Seguridad, Gestión de configuración y cambios, Despliegue y Operación, para usar cada término con su definición |
| **Configuración predominante** | Descriptiva |
| **Función predominante** | Informativa |
| **Obligatoriedad** | Opcional: un término se entiende de distintas maneras |
| **Alcance** | Sistema |
| **Ciclo de vida** | Acumulativo. |
| **Soporte** | Markdown, un archivo `glossary.md` en la raíz de la carpeta que contiene los artefactos del proyecto, con un glosario en tabla |
| **Estructura** | Definida por la ficha |
| **Origen** | Redactado |

## Descripción

El Diccionario define los términos del negocio que usa el sistema, con el sentido que tienen en él. Es el lenguaje común de los roles y de los agentes: cada artefacto usa cada término con la definición del Diccionario. Corresponde al lenguaje ubicuo del diseño guiado por el dominio (Evans, 2003).

## Bloques

| Bloque | Contenido | Configuración | Función | Técnica | Obligatoriedad |
|---|---|---|---|---|---|
| **Términos** | Cada término con su definición, los sinónimos que se evitan, su fuente y los términos relacionados. | Descriptiva | Informativa | Glosario en tabla, en orden alfabético | Obligatorio |

## Correspondencia con formatos

| Bloque | Markdown |
|---|---|
| **Términos** | Tabla con las columnas Término, Definición, Evitar, Fuente y Relacionados; una fila por término |

## Fuentes y criterios de aceptación

| Bloque | Fuentes | Criterio de aceptación |
|---|---|---|
| **Términos** | Conversación con quien tiene la necesidad; GuíaDeUso; LógicaDecisión de fuentes externas | Cada definición nombra el género y la diferencia del término, se entiende sin conocer el sistema y no usa el término definido. Cada término tiene un solo sentido, y cada sinónimo que se evita apunta al término que se usa. |

## Reglas propias

- **Un término, un sentido.** Cuando un término tiene dos sentidos en el negocio, se registran dos términos distintos.
- **Definición por género y diferencia.** La definición dice qué clase de cosa es el término y qué lo distingue de las demás de su clase, según Aristóteles, *Tópicos*.
- **Los sinónimos apuntan al término.** El sinónimo que se evita figura en la columna Evitar del término que se usa.
- **El Dominio usa los términos del Diccionario.** Cada entidad del Dominio tiene su término.
- **Lo que viene de una fuente externa conserva su fuente.** Un término definido por una norma o un acuerdo cita la fuente.

## Ejemplo

```markdown
| Término | Definición | Evitar | Fuente | Relacionados |
|---|---|---|---|---|
| Remito | Documento que acompaña una entrega y detalla las mercaderías que se entregan a un cliente. | Guía, nota de entrega | Logística | Entrega, Factura |
| Entrega | Traslado de mercaderías al cliente, que se documenta con uno o más remitos. | Despacho | Logística | Remito |
```

## Referencias

- Eric Evans, *Domain-Driven Design*, Addison-Wesley, 2003: lenguaje ubicuo.
- ISO 704:2022, *Terminology work — Principles and methods*.
- Aristóteles, *Tópicos*.
