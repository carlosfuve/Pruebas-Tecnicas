"""
Clases base abstractas para el sistema de clasificación de emails.

IMPORTANTE: NO MODIFIQUES ESTE ARCHIVO.

Este módulo define las interfaces que debes implementar.
"""
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime
from typing import Optional


@dataclass
class Email:
    """Representación de un email para clasificación."""
    
    client_id: int
    subject: str
    body: str
    sender: str
    fecha_envio: datetime


class Classifier(ABC):
    """Clase base abstracta para clasificadores de email."""
    
    @abstractmethod
    def classify(self, email: Email) -> Optional[str]:
        """
        Clasificar un email.
        
        Args:
            email: Email a clasificar
            
        Returns:
            Categoría asignada o None si no aplica ninguna regla
        """
        pass


class ClassifierDeserializer(ABC):
    """Clase base abstracta para deserializar configuraciones a clasificadores."""
    
    @abstractmethod
    def deserialize(self, config: dict) -> Classifier:
        """
        Convertir una configuración JSON a un clasificador.
        
        Args:
            config: Diccionario con la configuración del clasificador
            
        Returns:
            Instancia de Classifier configurada
        """
        pass


class NaturalLanguageConfigParser(ABC):
    """Clase base abstracta para parsear descripciones en lenguaje natural."""
    
    @abstractmethod
    def parse(self, natural_language: str) -> dict:
        """
        Convertir una descripción en lenguaje natural a configuración JSON.
        
        Args:
            natural_language: Descripción en texto natural de las reglas
            
        Returns:
            Diccionario con la configuración parseada
        """
        pass


class WrappedClassifier:
    """
    Clasificador que envuelve todo el proceso:
    1. Parsear descripción en lenguaje natural
    2. Deserializar a clasificador concreto
    3. Clasificar emails
    """
    
    _classifier: Classifier
    
    def __init__(
        self,
        nl_description: str,
        nl_config_parse: NaturalLanguageConfigParser,
        classifier_deserializer: ClassifierDeserializer
    ):
        """
        Inicializar el clasificador envuelto.
        
        Args:
            nl_description: Descripción en lenguaje natural de las reglas
            nl_config_parse: Parser de lenguaje natural a configuración
            classifier_deserializer: Deserializador de configuración a clasificador
        """
        config = nl_config_parse.parse(nl_description)
        self._classifier = classifier_deserializer.deserialize(config)
    
    def classify(self, email: Email) -> Optional[str]:
        """Clasificar un email usando el clasificador configurado."""
        return self._classifier.classify(email)
