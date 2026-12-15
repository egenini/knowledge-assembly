# Entregar un pedido

## Antes de empezar

- Los archivos que vinieron con el pedido, en cualquier formato: mails, documentos, planillas, grabaciones, maquetas, comprimidos.
- Quién lo pide, para decírselo al agente.

## Pasos

1. Elegí cómo entregarlo:
   - **Por la carpeta.** Copiá los archivos en `requests/inbox/` del proyecto. Si el pedido tiene varios archivos, ponelos en una carpeta con el nombre que quieras, por ejemplo `requests/inbox/cambio-facturacion/`. No numeres nada.
   - **Por la conversación.** Decile al agente que llegó un pedido y pasale las rutas de los archivos, o dónde están guardados cuando no se pueden copiar (una carpeta compartida, una página de la wiki).
2. Decile al agente quién lo pide y, cuando los archivos no lo dicen, qué se pide y para qué. El próximo agente que empiece una sesión en el proyecto también encuentra lo que dejaste en la carpeta, aunque no se lo digas.
3. Cuando un archivo no debe copiarse al proyecto (es muy grande, tiene datos personales o vive en otro sistema), decilo: el agente lo registra por referencia, con su ubicación.
4. Leé lo que informa el agente: el identificador del pedido (`REQ-001`, `REQ-002`…) y los archivos que registró.

## Resultado

La carpeta `requests/REQ-NNN-titulo/` tiene el registro `REQ-NNN.md` en estado `received` y tus archivos en `originals/`; `requests/inbox/` vuelve a quedar vacía. A partir de acá Análisis lee el pedido, transcribe lo que no es texto plano y deriva los requisitos; cada uno cita el pedido.

## Problemas frecuentes

| Mensaje | Qué hacer |
|---|---|
| `inbox/NOMBRE: llegó y no está registrado; registralo con new.` | Los archivos están en la carpeta y ningún agente los registró todavía. Pedile a un agente que tome los pedidos pendientes. |
| `RUTA no existe; no se creó ningún pedido.` | Una ruta que diste está mal. Revisala y volvé a darla. |
| `REQ-NNN: ARCHIVO tiene N MB, más de N MB; registralo por referencia (--ref) o guardalo con Git LFS.` | El archivo es demasiado grande para el proyecto. Pedile al agente que lo registre por referencia, o a quien mantiene el repositorio que use Git LFS. |
