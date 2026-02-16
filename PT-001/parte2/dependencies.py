from base import NaturalLanguageConfigParser, ClassifierDeserializer
from nl_config_parser import ChatGPTConfigParser
from deserializer import ClassifierDeserializerJSON
import os
from dotenv import load_dotenv

load_dotenv()

def get_nl_config_parser() -> NaturalLanguageConfigParser:
    """Obtener una instancia del parser de lenguaje natural"""
    
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        raise ValueError("OPENAI_API_KEY not found in environment variables")
    
    return ChatGPTConfigParser(api_key=api_key)


def get_classifier_deserializer() -> ClassifierDeserializer:
    """Obtener una instancia del deserializador de clasificadores"""
    return ClassifierDeserializerJSON()
