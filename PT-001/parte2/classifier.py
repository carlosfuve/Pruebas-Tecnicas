from base import Classifier, Email
from typing import List
import requests



class APIClassifier(Classifier):
    """Clasifica emails usando la API de la Parte 1."""

    def __init__(self, api_url:str):
        self.api_url = api_url
    
    def classify(self, email:Email) -> str | None:
        try:
            payload = {
                "client_id": email.client_id,
                "sent_date": email.fecha_envio.strftime("%Y-%m-%d %H:%M:%S"),
                "email_body": f"{email.subject}\n{email.body}"
            }
            
            response = requests.post(self.api_url, json=payload)
            
            if response.status_code == 200:
                data = response.json()
                return data.get("category")
            
            return None
            
        except Exception:
            return None
        

class ConditionClassifier(Classifier):
    """Clasifica emails basándose en condiciones simples."""

    def __init__(self, field:str, operator:str, value:str, category:str):
        self.operator = operator
        self.field = field
        self.value = value.lower()
        self.category = category
    
    def classify(self, email:Email) -> str | None:
        email_value = getattr(email, self.field, None)

        if email_value is None:
            return None

        email_value = email_value.lower()
        if self.operator == "contains" and self.value in email_value:
            return self.category
        elif self.operator == "equals" and self.value == email_value:
            return self.category
        
        return None

class SequentialClassifier(Classifier):
    """Clasifica emails basándose en la secuancia de clasificadores."""

    def __init__(self, classifiers:List[Classifier]):
        self.classifiers = classifiers
    
    def classify(self, email:Email) -> str | None:
        for classifier in self.classifiers:
            category = classifier.classify(email)
            if category is not None:
                return category
        
        return None