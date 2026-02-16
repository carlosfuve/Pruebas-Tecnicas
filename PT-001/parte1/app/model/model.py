from transformers import pipeline


class Model:
    """ Modelo usando la pipeline de transformers para la tarea zero-shot classification con la arquitectura mDeBERTa """
    def __init__(self):
        self.categories = {
            "Soporte técnico": "problemas accesos, problemas de login, contraseña, usuario, recuperar acceso",
            "Información servicios o promociones": "información sobre servicios, servicios compañia, consulta de tarifas, promociones, oferta, nuevos clientes, nuevo servicio",
            "Facturación": "factura, solicitud de factura, descargar factura, consultar factura, factura electrónica, importe factura, necesito mis facturas, cargos incorrectos",
            "Contratos": "contrato, firmar contrato, solicitud del contrato, contratado, modificar contrato, renovación",
            "Cambio de datos": "actualizar datos personales, cambio de dirección, cambio de titular, datos bancarios",
            "Solicitud de baja": "dar de baja",
            "Otros": "consulta, consultas generales, agradecimientos, quejas no específicas"
        }


        # "Recognai/bert-base-spanish-wwm-cased-xnli"
        self.model = pipeline("zero-shot-classification", model="MoritzLaurer/mDeBERTa-v3-base-mnli-xnli" )
    
    def predict(self, text: str) -> str:
        """Devuelve la categoria que predice el modelo"""
        expanded_labels = [f"{cat}: {desc}" for cat, desc in self.categories.items()]
        prediction = self.model(text, candidate_labels=expanded_labels, multi_label=False, hypothesis_template="Este email trata sobre {}.")
        return prediction['labels'][0].split(':')[0]