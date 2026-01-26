**ejemplo1**
usando este texto simple:busco un ático con dos habitaciones, moderno y espacioso ...

**devuelve**: 
```{
  "structured_filters": [
    {
      "field": "property_subtype",
      "operand": "equal",
      "value": "ático",
      "severity": 2,
      "reason": "ático",
      "negated": false
    },
    {
      "field": "num_rooms",
      "operand": "equal",
      "value": 2,
      "severity": 2,
      "reason": "dos habitaciones",
      "negated": false
    }
  ],
  "embedding_context": "moderno, espacioso"
}
```


y usando este texto:Busco un ático en Valencia capital, preferiblemente por Ruzafa. Es imprescindible que tenga terraza y aire acondicionado porque hace mucho calor. Que sea un edificio con calefacción central de gas natural. Me gustaría que tuviera 3 habitaciones y fuera exterior. Presupuesto máximo 300.000. Que sea un sitio moderno y con mucha luz.

**me devuelve esto**:
```{
  "structured_filters": [
    {
      "field": "property_subtype",
      "operand": "equal",
      "value": "ático",
      "severity": 2,
      "reason": "ático",
      "negated": false
    },
    {
      "field": "macro_location",
      "operand": "equal",
      "value": "Valencia",
      "severity": 2,
      "reason": "Valencia capital",
      "negated": false
    },
    {
      "field": "micro_location",
      "operand": "equal",
      "value": "Ruzafa",
      "severity": 1,
      "reason": "por Ruzafa",
      "negated": false
    },
    {
      "field": "extras",
      "operand": "contains",
      "value": "terraza",
      "severity": 3,
      "reason": "terraza",
      "negated": false
    },
    {
      "field": "extras",
      "operand": "contains",
      "value": "aire acondicionado",
      "severity": 3,
      "reason": "aire acondicionado",
      "negated": false
    },
    {
      "field": "heating_mode",
      "operand": "equal",
      "value": "central",
      "severity": 2,
      "reason": "calefacción central",
      "negated": false
    },
    {
      "field": "heating_type",
      "operand": "equal",
      "value": "gas natural",
      "severity": 2,
      "reason": "gas natural",
      "negated": false
    },
    {
      "field": "num_rooms",
      "operand": "equal",
      "value": 3,
      "severity": 1,
      "reason": "3 habitaciones",
      "negated": false
    },
    {
      "field": "is_exterior",
      "operand": "equal",
      "value": true,
      "severity": 1,
      "reason": "exterior",
      "negated": false
    },
    {
      "field": "price",
      "operand": "less_or_equal",
      "value": 300000,
      "severity": 2,
      "reason": "máximo 300.000",
      "negated": false
    }
  ],
  "embedding_context": "mucho calor, moderno, mucha luz"
}```