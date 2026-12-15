# Ver los pedidos pendientes

## Pasos

1. Preguntale al agente qué pedidos están pendientes, o ejecutá desde la raíz del proyecto:

   ```
   python <carpeta de la skill>/scripts/request_map.py list
   ```

2. Leé las dos partes: lo que está en la bandeja y todavía no se registró, y cada pedido con su estado.

## Resultado

Sabés qué está esperando. Los estados significan:

| Estado | Significado |
|---|---|
| `received` | Registrado; Análisis todavía no empezó. |
| `in-analysis` | Análisis lo está leyendo, transcribiendo y redactando. |
| `analyzed` | Sus requisitos, cuestiones y tareas están escritos; figuran en su Resultado. |
| `closed` | Todo lo que salió de él se entregó o se descartó. |
| `discarded` | No se toma; el motivo está en su Registro. |

La última línea cuenta lo pendiente, por ejemplo `1 en la bandeja, 2 recibidos para analizar.`
