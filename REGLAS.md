# Reglas de ruteo de tickets
 
## De dónde salen estas reglas
 
Un año atendiendo consultas de Mercado Libre y WhatsApp para un fabricante
de cortinas y toldos en Argentina (Coversun, 2025–2026).
 
Las reglas R1 a R10 salen de casos que se repitieron lo suficiente como para
tener una respuesta fija. No son hipótesis: son los errores de ruteo que
costaban tiempo o plata cuando se hacían a mano.
 
---
 
## Categorías
 
| Categoría | Qué cae acá | Acción por defecto |
|---|---|---|
| `preventa` | Todavía no compró. Precios, medidas, colores, disponibilidad, consultas técnicas previas a la compra | Responder con info de catálogo. Si pide cotización fuera de estándar, derivar a comercial |
| `estado_pedido` | Ya pagó y pregunta por su pedido en curso: preparación, despacho, modificaciones antes de que salga | Consultar sistema. Si pide modificación, validar stock y producción antes de confirmar |
| `reclamo_envio` | El paquete ya salió y algo falló en la logística: faltantes, demoras del transportista, daño en tránsito | Abrir reclamo con el operador logístico. Si es un faltante, despachar el repuesto por separado |
| `devolucion` | Quiere devolver o cambiar el producto completo | Informar política y costos de logística. Generar etiqueta si corresponde |
| `postventa` | Ya lo recibió. Instalación, uso, fallas de mecanismo, garantía | Enviar instructivo o guía de solución. Escalar a técnico si no se resuelve en el primer intercambio |
| `facturacion` | Comprobantes fiscales: factura A, B, notas de crédito, datos de facturación | Derivar a administración |
| `otro` | Nada de lo anterior: spam, consultas de empleo, mayoristas, mensajes sin contenido claro | Cola humana. Sin respuesta automática |
 
---
 
## Reglas que pisan la categoría
 
### R1 — Medidas especiales o fuera de estándar
 
**Regla:** Si el cliente consulta por cortinas o toldos con medidas que no
figuran en las publicaciones estándar, el ticket es `preventa`, no `otro`.
 
**Por qué:** Requiere cotización personalizada del área comercial antes de
derivar a fabricación o cerrar la venta. Mandarlo a `otro` desorganiza la
prioridad de presupuestos.
 
**Ejemplo real:** "Hola, necesito una cortina enrollable motorizada de 2,45m
de ancho por 2,10m de alto, ¿hacen a medida?"
 
---
 
### R2 — Reclamo por bulto faltante en transporte
 
**Regla:** Si el cliente reporta que recibió el paquete pero falta un
accesorio, soporte o paño, el ticket es `reclamo_envio`, no `devolucion`.
 
**Por qué:** No se trata de devolver el producto completo, sino de un faltante
logístico o de empaque que se resuelve enviando el repuesto por separado.
 
**Ejemplo real:** "Me llegó el pedido de las bandas verticales pero en la caja
no vinieron los ganchos de plástico para colgarlas."
 
---
 
### R3 — Dudas con el instructivo de instalación
 
**Regla:** Si el cliente **ya recibió** el producto y pregunta cómo colocar
los soportes o amurar el toldo, el ticket es `postventa`, no `otro`.
 
**Por qué:** Es asistencia técnica post-compra indispensable para evitar
roturas por mala instalación y reducir falsos reclamos de garantía.
 
**Ejemplo real:** "Hola, compré el kit de toldo enrollable para el balcón y no
entiendo bien a qué altura va el soporte lateral en la pared de ladrillo
hueco."
 
---
 
### R4 — Modificación de pedido post-pago
 
**Regla:** Si el cliente ya abonó pero pide cambiar el color o la medida antes
del despacho, el ticket es `estado_pedido`, no `preventa`.
 
**Por qué:** La venta ya está cerrada, por lo que el requerimiento impacta
directo sobre la línea de producción y logística actual, requiriendo
validación de stock.
 
**Ejemplo real:** "Hola, acabo de comprar las cortinas roller Blackout color
gris, ¿las podré cambiar por blancas antes de que las manden?"
 
---
 
### R5 — Pregunta por otro producto
 
**Regla:** Si el cliente ya compró pero pregunta por un producto distinto al
que compró, el ticket es `preventa`, no `postventa`.
 
**Por qué:** Es una venta nueva, no un problema con la anterior. Rutearlo a
postventa lo manda a la cola equivocada y se pierde la oportunidad de venta.
 
**Ejemplo real:** "Hola, les compré la blackout del living el mes pasado.
¿Tienen sunscreen para una ventana de 1,20?"
 
---
 
### R6 — Rotura o falla dentro del período de garantía
 
**Regla:** Si el cliente reporta un mal funcionamiento del mecanismo (traba,
cadena o motor tubular) dentro de los primeros meses, el ticket es
`postventa`, no `devolucion`.
 
**Por qué:** Muchas veces se soluciona indicando cómo tensar la cadena o
resetear el fin de carrera del motor, evitando un costoso proceso logístico
de devolución total.
 
**Ejemplo real:** "El mecanismo de la cortina roller se trabó a mitad de
recorrido y la cadenita gira en vacío, ¿cómo lo puedo solucionar?"
 
---
 
### R7 — Cambio por error de medida del cliente
 
**Regla:** Si el cliente compró una cortina estándar y se equivocó al medir el
vano, el ticket es `devolucion`, no `reclamo_envio`.
 
**Por qué:** El envío se hizo correctamente según la compra, por lo que aplica
la política de cambio/devolución con costos de logística a cargo del
comprador.
 
**Ejemplo real:** "Hola, pedí las cortinas de 1,40 pero me equivoqué en la
ventana de la cocina, necesito cambiarlas por las de 1,20."
 
---
 
### R8 — Demora excesiva en el transporte asignado
 
**Regla:** Si el paquete figura en viaje pero superó más de 5 días de la fecha estimada de
entrega por la empresa logística, el ticket es `reclamo_envio`, no
`estado_pedido`.
 
**Por qué:** El problema ya no depende de la preparación interna del taller,
sino de un reclamo activo contra el operador logístico (correo/expreso).
 
**Ejemplo real:** "El paquete de los toldos salió del depósito hace 6 días y
el seguimiento de la empresa de logística quedó tildado en la misma
sucursal."
 
**Excepción:** Si el cliente dice que pasaron más de 14 días corridos
desde la compra y el pedido no llegó, el ticket es `reclamo_envio`
aunque no se sepa si el paquete fue despachado. Pasado ese plazo el
reclamo es válido en cualquier etapa.

<!-- VALIDAR: 14 días es una estimación, no un dato operativo medido.
Confirmar contra el tiempo real de entrega antes de usar en producción. -->

---
 
### R9 — Solicitud de comprobante fiscal
 
**Regla:** Si el cliente escribe exclusivamente para pedir factura A o
cualquier comprobante fiscal tras la compra, el ticket es `facturacion`, no
`estado_pedido` ni `otro`.
 
**Por qué:** La acción es derivar a administración, no consultar el estado del
pedido. Rutearlo a `estado_pedido` llena la cola de producción con pedidos
administrativos y demora un trámite que en Mercado Libre es de alto volumen y
tiene plazos fiscales.
 
**Ejemplo real:** "Hola, les hice la compra de las bandas para la oficina ayer
por Mercado Libre, ¿me podrán emitir factura A por favor?"
 
---
 
### R10 — Consulta técnica previa sobre superficies difíciles
 
**Regla:** Si el cliente pregunta si puede amurar los soportes en durlock o
techos de chapa **antes de comprar**, el ticket es `preventa`, no `postventa`.
 
**Por qué:** Requiere asesoramiento técnico preventivo para recomendar los
tarugos o soportes adecuados antes de que concrete la transacción.
 
**Ejemplo real:** "Hola, quiero comprar un toldo brazo stor para un balcón que
tiene techo de chapa y durlock arriba, ¿se puede instalar igual?"
 
> **Nota sobre R3 y R10:** describen el mismo texto del cliente ("cómo
> instalo esto") y lo rutean distinto según si la compra ya ocurrió. Es la
> distinción más fina del documento y la que el modelo falla primero si no
> está explícita.
 
---
 
### R11 — Ticket con dos intenciones  <!-- VALIDAR -->
 
**Regla:** Si un ticket contiene un problema y una consulta comercial al mismo
tiempo, gana el problema. La consulta se responde como nota secundaria, pero
el ruteo va a la cola del problema.
 
**Por qué:** El problema tiene un plazo de respuesta y un cliente molesto
atrás; la consulta de venta puede esperar unas horas. Si se rutea a `preventa`,
el problema queda sin atender en una cola que no lo mira.
 
**Ejemplo real:** "Me llegó el soporte roto y aparte quería saber si tienen
sunscreen beige." → `reclamo_envio`, con la consulta de sunscreen anotada en
la respuesta.
 
---

### R12 — Consulta de uso o cuidado sin señal de compra

**Regla:** Si el cliente pregunta cómo usar, limpiar o mantener un
producto, o pide repuestos, y el mensaje no dice que lo compró acá,
el ticket es `otro` con confianza baja. No asumir la compra.

**Por qué:** Mucha gente que nunca compró consigue el número y pide
consejos o repuestos. Tratarlos como postventa mete una consulta
comercial en la cola de soporte, y de paso se pierde un lead.

**Ejemplo real:** "¿cómo la limpio? ¿se puede lavar la tela o solo
pasar un trapo?"

---

## Umbral de aprobación  <!-- VALIDAR EL NÚMERO -->
 
Las devoluciones y reembolsos **no se aprueban de forma automática** por
encima del **20% del valor del pedido**. Por encima de ese límite, el ticket
va a cola humana con la clasificación hecha y el motivo adjunto.
 
El umbral está definido como porcentaje y no como monto fijo en pesos a
propósito: un monto fijo en ARS queda obsoleto en pocos meses y obliga a
tocar la configuración cada vez que cambian los precios de lista.
 
---
 
## Qué pasa cuando el modelo no está seguro
 
El sistema **no adivina**. Si la clasificación no alcanza el nivel de
confianza mínimo, el ticket se marca como `otro` y va a cola humana sin
respuesta automática.
 
Tres reglas que no se negocian:
 
1. **Nunca inventar una categoría** que no esté en la tabla de arriba.
2. **Nunca responder automáticamente** sobre una clasificación de baja
   confianza. Un mensaje equivocado a un cliente cuesta más que una demora.
3. **Registrar el caso** para revisarlo. Un ticket que el modelo no supo
   clasificar suele señalar una regla que falta en este archivo, no un fallo
   del modelo.
Este mismo criterio se usó en velia-core: ante ambigüedad, devolver
`desconocido` y escalar, en lugar de forzar una respuesta.
 