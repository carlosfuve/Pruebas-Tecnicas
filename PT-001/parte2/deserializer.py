from base import ClassifierDeserializer, Classifier
from classifier import APIClassifier, ConditionClassifier, SequentialClassifier

class ClassifierDeserializerJSON(ClassifierDeserializer):

    def deserialize(self, config) -> Classifier:
        """Devuelve el classificador según el tipo especificado en la configuración que recibe"""
        classifier_type = config.get("type")

        if classifier_type == "condition":
            return ConditionClassifier(field=config['field'], operator=config['operator'], value=config['value'], category=config['category'])
        elif classifier_type == "api":
            return APIClassifier(api_url=config['url'])
        elif classifier_type == "sequential":
            return self.deserialize_sequential(config)
        else:
            raise ValueError(f"Unknown classifier type: {classifier_type}")
    
    def deserialize_sequential(self, config) -> SequentialClassifier:
        classifiers = []
        for classifier_config in config["classifiers"]:
            classifier = self.deserialize(classifier_config)
            classifiers.append(classifier)
        return SequentialClassifier(classifiers)