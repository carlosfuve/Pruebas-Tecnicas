# Explicación solución

El objetivo de la `parte2` es implementar un sistema capaz de clasificar correos a partir de descripciones en lenguaje natural.

Para lograr esto, he dividido la solución en tres componentes principales:

1.  **Parser de Lenguaje Natural (`nl_config_parser.py`):**
    He implementado la clase `ChatGPTConfigParser` que utiliza la API de OpenAI con el modelo `gpt-4o-mini`. Escribí un prompt para que el modelo devuelva un json con la estructura adecuada.
    -   Soporta reglas condicionales simples.
    -   Soporta la delegación al clasificador por defecto, el endpoint de la Parte 1.
    -   Soporta secuencias de reglas.

2.  **Deserialización (`deserializer.py`):**
    He implementado `ClassifierDeserializerJSON`, que recibe el json generado por el parser y lo convierte en objetos clasificadores. A partir del campo type del json devuelve un objeto de la clase correspondiente. Una de las siguientes sublcases de Classifier: `ConditionClassifier`, `APIClassifier` o `SequentialClassifier`.

3.  **Ejecución de Clasificación (`classifier.py`):**
    He implementado las subclases de `Classifier` que reciben un email y devuelven la categoría correspondiente o `None` si no se puede clasificar.
    -   `ConditionClassifier`: Evalúa condiciones simples, contiene o igual, sobre campos del email: asunto, cuerpo o emisor.
    -   `APIClassifier`: Realiza una petición HTTP POST a la API desarrollada en la Parte 1. En el caso que la API falle o devuelva error, este clasificador retorna `None`.
    -   `SequentialClassifier`: Itera sobre una lista de clasificadores y devuelve el resultado del primero que logre clasificar el email.

## Flujo iniciación test

Para ejecutar los test, ejecuta en la terminal el comando siguiente:

```bash
pip install -r requirements.txt && python -m pytest test.py -v
```

Este comando instala las dependencias y ejecuta los tests.

# Estructura del proyecto

-   **`parte2/`**:
    -   **`nl_config_parser.py`**: Implementación de `ChatGPTConfigParser`. Contiene la lógica de comunicación con OpenAI y el prompt que recibe el modelo.
    -   **`deserializer.py`**: Implementación de `ClassifierDeserializerJSON`. Convierte la configuración json en objetos.
    -   **`classifier.py`**: Implementación de las subclases de `Classifier` (`APIClassifier`, `ConditionClassifier`, `SequentialClassifier`).
    -   **`requirements.txt`**: Dependencias necesarias para ejecutar los tests.

# Decisiones técnicas

No se detallan decisiones técnicas adicionales, ya que considero que la implementación es trivial y no hay aspectos relevantes que destacar.