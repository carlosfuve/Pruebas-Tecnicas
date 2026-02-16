"""
Tests para el sistema de clasificación por lenguaje natural.

IMPORTANTE: NO MODIFIQUES ESTE ARCHIVO.

Ejecutar con:
    python test.py
    
O con pytest:
    python -m pytest test.py -v
"""
import unittest
from datetime import datetime

from base import (
    ClassifierDeserializer,
    Email,
    NaturalLanguageConfigParser,
    WrappedClassifier,
)
from dependencies import get_nl_config_parser, get_classifier_deserializer


class TestNaturalLanguageClassifier(unittest.TestCase):
    """Tests para el clasificador configurable por lenguaje natural."""

    _nl_config_parser: NaturalLanguageConfigParser
    _classifier_deserializer: ClassifierDeserializer
    _sample_email_1: Email

    def setUp(self) -> None:
        """Configurar fixtures antes de cada test."""
        self._nl_config_parser = get_nl_config_parser()
        self._classifier_deserializer = get_classifier_deserializer()
        self._sample_email_1 = Email(
            client_id=1,
            subject="Urgente",
            body="Oferta",
            sender="test@gmail.com",
            fecha_envio=datetime.now()
        )

    def test_single_rule(self) -> None:
        """Test: primera regla coincide con el email."""
        nl_description = """
        Si el asunto contiene la palabra "Urgente", clasificarlo como "urgente". 
        Si el cuerpo contiene la palabra "oferta", clasificarlo como "promo". 
        Si no, usar el clasificador por defecto.
        """
        classifier = self._build_classifier(nl_description)
        self.assertEqual("urgente", classifier.classify(self._sample_email_1))

    def test_second_rule(self) -> None:
        """Test: segunda regla coincide cuando la primera no aplica."""
        nl_description = """
        Si el cuerpo contiene la palabra "virus", clasificarlo como "spam".
        Si el asunto contiene la palabra "Urgente", clasificarlo como "urgente".  
        Si no, usar el clasificador por defecto.
        """
        classifier = self._build_classifier(nl_description)
        self.assertEqual("urgente", classifier.classify(self._sample_email_1))

    def test_no_category(self) -> None:
        """Test: email vacío no coincide con ninguna regla."""
        nl_description = """
        Si el cuerpo contiene la palabra "virus", clasificarlo como "spam".
        Si el asunto contiene la palabra "oferta", clasificarlo como "promo".
        """
        classifier = self._build_classifier(nl_description)

        empty_email = Email(
            client_id=1,
            subject="",
            body="",
            sender="",
            fecha_envio=datetime.now()
        )
        self.assertEqual(None, classifier.classify(empty_email))

    def test_subject_is(self) -> None:
        """Test: operador 'equals' funciona correctamente."""
        nl_description = """
        Si el asunto es "Su teléfono está infectado", clasificarlo como "spam".
        Si no, usar el clasificador por defecto.
        """
        classifier = self._build_classifier(nl_description)

        email = Email(
            client_id=1,
            subject="Su teléfono está infectado",
            body="",
            sender="",
            fecha_envio=datetime.now()
        )

        self.assertEqual("spam", classifier.classify(email))

    def test_default_classifier(self) -> None:
        """Test: clasificador por defecto (API) devuelve None para cliente con impagos."""
        nl_description = """
        Usa siempre el clasificador por defecto.
        """

        classifier = self._build_classifier(nl_description)

        email = Email(
            client_id=8,  # Este cliente tiene impagos en la BD
            subject="",
            body="",
            sender="test@gmail.com",
            fecha_envio=datetime.now()
        )

        # El clasificador API devuelve None si cliente tiene impagos o API no disponible
        self.assertEqual(None, classifier.classify(email))

    def test_english(self) -> None:
        """Test: descripciones en inglés funcionan correctamente."""
        nl_description = """
        If the subject happens to contain the word "CNMC", classify it as "cnmc". 
        If the body contains the word "offer", classify it as "promo". 
        If the sender is "julian@gmail.com", classify it as "blacklist".
        If not, use the default classifier.
        """
        classifier = self._build_classifier(nl_description)

        email = Email(
            client_id=1,
            subject="Hello",
            body="Hello",
            sender="julian@gmail.com",
            fecha_envio=datetime.now()
        )
        self.assertEqual("blacklist", classifier.classify(email))

    def test_different(self) -> None:
        """Test: sintaxis diferente de reglas funciona."""
        nl_description = """
        Primera regla: asigna la categoría "blacklist" si el remitente es "julian@gmail.com"
        Segunda regla: asigna la categoría "spam" si el asunto contiene la palabra "virus"
        Regla por defecto: usa el clasificador por defecto
        """
        classifier = self._build_classifier(nl_description)

        email = Email(
            client_id=1,
            subject="virus",
            body="Hello",
            sender="julian@gmail.com",
            fecha_envio=datetime.now()
        )
        self.assertEqual("blacklist", classifier.classify(email))

    def _build_classifier(self, nl_description: str) -> WrappedClassifier:
        """Helper para construir un clasificador a partir de descripción NL."""
        return WrappedClassifier(
            nl_description,
            self._nl_config_parser,
            self._classifier_deserializer
        )


if __name__ == "__main__":
    unittest.main()
