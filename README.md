    # ticket-router

Clasificador y ruteador de tickets de atención al cliente de e-commerce, en Python y con un LLM.

## Por qué existe
Durante un año atendí consultas de clientes por WhatsApp y Mercado Libre en una empresa de e-commerce.
Las reglas de este proyecto salen de esa experiencia: qué consulta va a qué área y qué hacer cuando falta información.

## Cómo funciona
- Las reglas de negocio viven en `REGLAS.md` y se leen cada vez que corre el programa, no están escritas en el código. Para cambiar una regla no hace falta tocar Python.
- `src/clasificador.py` le pasa el ticket y las reglas a Claude, a través de la API de Anthropic.
- Extrae la respuesta aunque vengan bloques de razonamiento, y verifica que el modelo no haya cortado la respuesta por límite de tokens.

## Cómo se mide
- `evals/tickets.csv`: 21 tickets etiquetados a mano.
- `src/evaluar.py`: corre los 21 casos y muestra cada falla en detalle.
- Resultado: **21/21 en tres corridas seguidas.**

## Lo que aprendí
1. **Una corrida no es una medición.** El mismo set dio 20/20 y 19/20 sin cambiar nada. Por eso lo corro varias veces.
2. **A veces el error estaba en la etiqueta.** Dos casos fallaban porque pedían información que el cliente nunca da.
   De ahí salieron una regla nueva (R12) y una excepción a R8.
3. **El modelo lee las reglas literalmente.** Una vez citó un `___` que yo había dejado sin completar en `REGLAS.md`.

## Cómo correrlo
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```
Crear un archivo `.env` con `ANTHROPIC_API_KEY=tu_clave`, y correr:
```
python src/evaluar.py
```

## Pendiente
- Guardrail para casos dudosos
- Tests con pytest simulando el LLM
- Interfaz en Slack