import json
import os
from pathlib import Path
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
cliente = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

REGLAS = (Path(__file__).parent.parent / "REGLAS.md").read_text(encoding="utf-8")

PLANTILLA = """Sos un clasificador de tickets de atención al cliente de un
fabricante de cortinas y toldos en Argentina.

Clasificá el ticket en UNA categoría siguiendo estas reglas de negocio:

<reglas>
[[REGLAS]]
</reglas>

Devolvé SOLO un objeto JSON, sin texto antes ni después:

{"categoria": "...", "regla_aplicada": "R1" o null, "confianza": "alta",
 "razon": "una oración"}

Condiciones de salida:
- "categoria" es una de: preventa, estado_pedido, reclamo_envio,
  devolucion, postventa, facturacion, otro.
- Si aplica una regla R1-R11, nombrala en "regla_aplicada". Si no aplica
  ninguna, poné null.
- "confianza" es alta, media o baja.
- Si el ticket no alcanza para decidir, "categoria" es "otro" y
  "confianza" es "baja". No adivines.

Ticket:
[[TICKET]]"""

def armar_prompt(ticket):
    return PLANTILLA.replace("[[REGLAS]]", REGLAS).replace("[[TICKET]]", ticket)

def extraer_texto(respuesta):
    for bloque in respuesta.content:
        if bloque.type == "text":
            return bloque.text
    raise ValueError("La respuesta no contiene texto")

def clasificar(ticket):
    respuesta = cliente.messages.create(
        model="claude-haiku-5-5",
        max_tokens=2000,
        messages=[{"role": "user", "content": armar_prompt(ticket)}],
    )
    if respuesta.stop_reason == "max_tokens":
        raise ValueError("La respuesta se cortó por max_tokens")
    texto = extraer_texto(respuesta)
    return json.loads(texto)

if __name__ == "__main__":
    print(clasificar("no me llegó el pedido que hice hace dos semanas"))