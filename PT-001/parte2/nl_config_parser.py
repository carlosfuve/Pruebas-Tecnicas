from openai import OpenAI
from base import NaturalLanguageConfigParser
import json

class ChatGPTConfigParser(NaturalLanguageConfigParser):
    """Parser que usa GPT-4o-mini para convertir reglas en texto natural a json"""

    def __init__(self, api_key:str):
        self.client = OpenAI(api_key=api_key)
        self.model = "gpt-4o-mini"

    def parse(self, natural_language):
        system_prompt = """
                Debes convertir las reglas a este formato:

                Para condiciones simples:
                {
                "type": "condition",
                "field": "subject" | "body" | "sender",
                "operator": "contains" | "equals",
                "value": "texto a buscar",
                "category": "categoría asignada"
                }

                Para el clasificador por defecto (API):
                {
                "type": "api",
                "url": "http://localhost:8000/classify-email"
                }

                Para múltiples reglas en secuencia:
                {
                "type": "sequential",
                "classifiers": [
                    {regla 1},
                    {regla 2},
                    {clasificador por defecto}
                ]
                }

                REGLAS DE CONVERSIÓN:
                - "asunto" o "subject" → field: "subject"
                - "cuerpo" o "body" → field: "body"
                - "remitente" o "sender" → field: "sender"
                - "contiene" o "contains" → operator: "contains"
                - "es" o "equals" o "es igual a" → operator: "equals"
                - "clasificador por defecto" o "default classifier" → {"type": "api", "url": "http://localhost:8000/classify-email"}

                IMPORTANTE:
                - Si hay MÚLTIPLES reglas, usa "type": "sequential"
                - El clasificador por defecto SIEMPRE va al final de la lista
                - Los valores (value) deben ser exactamente como aparecen en el texto
                - Responde SOLO con el JSON, sin explicaciones ni markdown
            """

        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": f"Eres un experto en convertir reglas de clasificación de emails en lenguaje natural a JSON.\n{natural_language}"}
                ],
                temperature=0,
                response_format={"type": "json_object"}
            )
            
            config = json.loads(response.choices[0].message.content)
            return config
            
        except Exception as e:
            raise ValueError(f"Error parsing natural language: {str(e)}")