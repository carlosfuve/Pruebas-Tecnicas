# Parte 2: Sistema de Reglas con Lenguaje Natural

## Objetivo

Implementar un sistema que permita configurar reglas de clasificación mediante descripciones en lenguaje natural.

## Concepto

Un usuario debería poder escribir reglas como:

```
Si el asunto contiene la palabra "urgente", clasificarlo como "urgente".
Si el remitente es "spam@evil.com", clasificarlo como "spam".
Si no, usar el clasificador por defecto.
```

Y el sistema debería:
1. **Parsear** el texto natural y convertirlo a una configuración JSON
2. **Deserializar** el JSON a objetos Classifier ejecutables
3. **Clasificar** emails usando las reglas definidas

---

## Arquitectura

```
┌─────────────────────┐     ┌──────────────────────┐     ┌──────────────────┐
│  Descripción NL     │────▶│  NL Config Parser    │────▶│  Config JSON     │
│  "Si el asunto..."  │     │                      │     │  {type: ...}     │
└─────────────────────┘     └──────────────────────┘     └────────┬─────────┘
                                                                   │
                                                                   ▼
┌─────────────────────┐     ┌──────────────────────┐     ┌──────────────────┐
│  classify(email)    │◀────│  Classifier          │◀────│  Deserializer    │
│  → "urgente"        │     │                      │     │                  │
└─────────────────────┘     └──────────────────────┘     └──────────────────┘
```

---

## Clases a Implementar

### 1. NaturalLanguageConfigParser

Convierte texto natural a configuración JSON.

```python
class NaturalLanguageConfigParser(ABC):
    @abstractmethod
    def parse(self, natural_language: str) -> dict:
        """Convertir descripción NL a JSON."""
        pass
```

### 2. ClassifierDeserializer

Convierte JSON a clasificadores ejecutables.

```python
class ClassifierDeserializer(ABC):
    @abstractmethod
    def deserialize(self, config: dict) -> Classifier:
        """Convertir config JSON a Classifier."""
        pass
```

### 3. Clasificadores Concretos

Debes implementar al menos:

- **ConditionClassifier** - Evalúa condiciones (contains, equals)
- **APIClassifier** - Llama a la API de la Parte 1
- **SequentialClassifier** - Ejecuta clasificadores en secuencia

---

## Formato JSON Esperado

### Condición Simple

```json
{
  "type": "condition",
  "field": "subject",      
  "operator": "contains",  
  "value": "urgente",
  "category": "urgente"
}
```

Campos válidos: `subject`, `body`, `sender`
Operadores válidos: `contains`, `equals`

### Clasificador por Defecto (API)

```json
{
  "type": "api",
  "url": "http://localhost:8000/classify-email"
}
```

**Nota:** Para construir el request a la API de la Parte 1:
- `client_id`: Usar el `client_id` del Email
- `sent_date`: Convertir `fecha_envio` al formato `YYYY-MM-DD HH:MM:SS`
- `email_body`: Concatenar `subject` y `body` del Email (ej: `f"{email.subject}\n{email.body}"`)

La API devolverá `403 Forbidden` si el cliente tiene impagos. En ese caso, el APIClassifier debe devolver `None`.

### Secuencia de Clasificadores

```json
{
  "type": "sequential",
  "classifiers": [
    {"type": "condition", ...},
    {"type": "condition", ...},
    {"type": "api", ...}
  ]
}
```

---

## Tests a Pasar

El archivo `test.py` contiene los tests que tu implementación debe pasar.

**NO MODIFIQUES** los archivos `base.py` ni `test.py`.

### Ejecutar Tests

```bash
python test.py
```

O con pytest:

```bash
pip install pytest
python -m pytest test.py -v
```

---

## Archivo dependencies.py

Debes implementar estas funciones factory:

```python
def get_nl_config_parser() -> NaturalLanguageConfigParser:
    """Retorna tu implementación del parser."""
    pass

def get_classifier_deserializer() -> ClassifierDeserializer:
    """Retorna tu implementación del deserializer."""
    pass
```

---

## Ejemplos de Lenguaje Natural a Soportar

### Español

```
Si el asunto contiene la palabra "Urgente", clasificarlo como "urgente".
Si el cuerpo contiene la palabra "oferta", clasificarlo como "promo".
Si no, usar el clasificador por defecto.
```

### Inglés

```
If the subject contains the word "CNMC", classify it as "cnmc".
If the body contains the word "offer", classify it as "promo".
If the sender is "julian@gmail.com", classify it as "blacklist".
If not, use the default classifier.
```

### Sintaxis Alternativa

```
Primera regla: asigna la categoría "blacklist" si el remitente es "julian@gmail.com"
Segunda regla: asigna la categoría "spam" si el asunto contiene la palabra "virus"
Regla por defecto: usa el clasificador por defecto
```

---

## Entregables

1. **Implementación de clases** que pasen todos los tests
2. **dependencies.py** con las funciones factory
3. **requirements.txt** con dependencias

---

## Notas

- Para parsear el lenguaje natural puedes recurrir a modelos de lenguaje, como GPT. Te proporcionamos una API key de una cuenta de OpenAI que tiene permiso para usar únicamente el modelo ”gpt-4o-mini”. Esta cuenta tiene un límite de uso restringido y debes hacer un uso responsable de la misma, con el único objetivo de completar la prueba técnica.

### Configuración de API Key

La API key de OpenAI se encuentra en el archivo `.env` de esta carpeta. Para usarla en tu código:

```python
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
```

**IMPORTANTE:** No subas el archivo `.env` a GitHub. Está incluido en `.gitignore` para proteger la API key.

- El clasificador por defecto debe llamar a la API de la Parte 1
- Si la API no está disponible, el APIClassifier debe devolver `None`
