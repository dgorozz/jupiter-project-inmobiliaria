# USER INPUT EXTRACTION service

Este servicio se encarga de extraer datos estructurados a partir del input de texto libre del usuario.

Utiliza Gemini con un system prompt para realizar la extracción. El system prompt puede verse en `system-prompt.md`.

## Configuración

este servicio hace uso de modelos Gemini de Google, por lo que es necesario una API KEY para poder usarlos.

Para obtener la API KEY, visitar Google AI Studio para crear un proyecto gratuito y generar la API KEY.

Crear un archivo `.env` con el campo `GEMINI_API_KEY` y el valor de la key. Automáticamente el docker-compose.yaml leerá este archivo para usar esa varibale de entorno.

## Uso

Clona el repo y navega con la terminal a `services/user-data-extraction`. Ahí ejecuta `docker compose up --build`.

Esto lanzará el servicio en el localhost, en el puerto 8000.

Para usarlo, hacer petición POST a /extract con un JSON en el cuerpo con el siguiente formato:

```json
{
    "text": "busco un ático con dos habitaciones, moderno y espacioso ..."
}
```

El servicio devolverá un JSON con los valores extraídos.

### Ejemplo

Input:
```json
{
    "text": "Busco un ático en Valencia capital, preferiblemente por Ruzafa. Es imprescindible que tenga terraza y aire acondicionado porque hace mucho calor. Que sea un edificio con calefacción central de gas natural. Me gustaría que tuviera 3 habitaciones y fuera exterior. Presupuesto máximo 300.000. Que sea un sitio moderno y con mucha luz."
}
```

Output:
```json
{
    "structured_filters": [
        {
            "field": "property_subtype",
            "operand": "equal",
            "value": "ático",
            "severity": 2,
            "reason": "Busco un ático"
        },
        {
            "field": "macro_location",
            "operand": "equal",
            "value": "Valencia",
            "severity": 2,
            "reason": "en Valencia capital"
        },
        {
            "field": "micro_location",
            "operand": "equal",
            "value": "Ruzafa",
            "severity": 1,
            "reason": "preferiblemente por Ruzafa"
        },
        {
            "field": "extras",
            "operand": "contains",
            "value": "terraza",
            "severity": 3,
            "reason": "Es imprescindible que tenga terraza"
        },
        {
            "field": "extras",
            "operand": "contains",
            "value": "aire acondicionado",
            "severity": 3,
            "reason": "y aire acondicionado"
        },
        {
            "field": "heating_mode",
            "operand": "equal",
            "value": "central",
            "severity": 2,
            "reason": "calefacción central"
        },
        {
            "field": "heating_type",
            "operand": "equal",
            "value": "gas natural",
            "severity": 2,
            "reason": "de gas natural"
        },
        {
            "field": "num_rooms",
            "operand": "equal",
            "value": 3,
            "severity": 1,
            "reason": "Me gustaría que tuviera 3 habitaciones"
        },
        {
            "field": "is_exterior",
            "operand": "equal",
            "value": true,
            "severity": 1,
            "reason": "y fuera exterior"
        },
        {
            "field": "price",
            "operand": "less_or_equal",
            "value": 300000,
            "severity": 3,
            "reason": "Presupuesto máximo 300.000"
        }
    ],
    "embedding_context": "moderno, mucha luz"
}
```

## Siguientes pasos

- Depurar el system prompt con todos los parámetros que vayamos necesitando.
- Mejorar el uso de API KEYS, que no sea mediante un .env (qué otra forma es mejor?)
- Chequear si otros modelos son mejores (usar modelos open source de Hugging Face para abaratar costes?)