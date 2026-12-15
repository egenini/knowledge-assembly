# Agregar un archivo a un pedido

## Antes de empezar

- El identificador del pedido (`REQ-NNN`), o su título; el agente lo encuentra.
- El archivo nuevo, o dónde está guardado.

## Pasos

1. Decile al agente a qué pedido pertenece el archivo y pasale la ruta, o la ubicación cuando el archivo no debe copiarse.
2. Si el archivo es una versión nueva de uno ya enviado, decilo: el original queda como estaba y la versión nueva se agrega como otro archivo.
3. Leé lo que informa el agente: el archivo agregado y la entrada en el Registro del pedido.

## Resultado

El archivo está en `originals/` con su fila en Originales, y el Registro del pedido tiene la fecha y el archivo agregado.

## Problemas frecuentes

| Mensaje | Qué hacer |
|---|---|
| `REQ-NNN no existe.` | El identificador está mal. Pedile al agente la lista de pedidos. |
| `REQ-NNN: ARCHIVO cambió desde que se recibió; los originales no se editan.` | Alguien editó un archivo recibido. Volvé a poner la versión recibida y agregá la nueva como otro archivo. |
