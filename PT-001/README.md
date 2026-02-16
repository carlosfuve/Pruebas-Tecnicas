# Prueba Técnica - Data Scientist

## Contexto

Eres parte del equipo de Data Science de ****. El departamento de Atención al Cliente necesita optimizar su operación mediante sistemas inteligentes de clasificación y análisis de datos.

---

## Estructura de la Prueba

La prueba consta de **3 partes**:

| Parte | Descripción |
|-------|-------------|
| **1** | API de Clasificación de Emails |
| **2** | Sistema de Reglas con Lenguaje Natural |
| **3** | Análisis Exploratorio de Datos |

---

## Parte 1: API de Clasificación de Emails

Desarrollar una API REST que clasifique correos electrónicos en categorías, verificando impagos y usando Docker + MySQL.

**Tecnologías:** Python, FastAPI/Flask, Docker, MySQL

---

## Parte 2: Sistema de Reglas con Lenguaje Natural

Implementar un sistema que convierta descripciones en lenguaje natural en clasificadores ejecutables, integrando la API de la Parte 1.

**Tecnologías:** Python, OpenAI API (gpt-4o-mini)

---

## Parte 3: Análisis Exploratorio de Datos

Analizar un dataset de 100 tickets de soporte para extraer insights accionables sobre operación y satisfacción del cliente.

**Tecnologías:** Python, Jupyter, Pandas, Matplotlib/Seaborn

---

## Estructura de Archivos

```
Envío_optimizado/
├── README.md                  # Este archivo (overview)
│
├── parte1/                    # API de Clasificación
│   ├── README.md              # Enunciado completo
│   ├── API_SPECIFICATION.md   # Especificación del endpoint
│   ├── compose.yaml           # Docker Compose
│   ├── mysql/init.sql         # BD con emails y clientes
│   └── app/
│       ├── Dockerfile
│       └── main.py
│
├── parte2/                    # Sistema de Lenguaje Natural
│   ├── README.md              # Enunciado completo
│   ├── .env                   # API key de OpenAI (NO subir a Git)
│   ├── base.py                # Clases abstractas (NO MODIFICAR)
│   ├── test.py                # Tests (NO MODIFICAR)
│   └── dependencies.py        # Para implementar
│
└── parte3/                    # Análisis Exploratorio
    ├── README.md              # Enunciado completo
    └── dataset.csv            # Dataset de tickets (100 registros)
```

---

## Evaluación

Tu solución será evaluada según:

| Criterio | Peso |
|----------|------|
| Funcionalidad correcta | 30% |
| Calidad del código | 25% |
| Documentación y decisiones técnicas | 20% |
| Arquitectura y diseño | 15% |
| Creatividad y mejoras adicionales | 10% |

Cada parte tiene criterios específicos detallados en su README correspondiente.

---

## Instrucciones de Entrega

1. Mantén la estructura de carpetas proporcionada
2. Completa cada parte en su carpeta correspondiente
3. Incluye `requirements.txt` en cada parte con dependencias
4. Asegúrate de que Parte 1 funciona con `docker compose up`
5. Verifica que Parte 2 pasa todos los tests antes de entregar
6. Documenta decisiones técnicas importantes

---

## Preguntas Frecuentes

**¿Las partes son independientes?**
- Parte 1 y Parte 3 son totalmente independientes
- Parte 2 requiere que Parte 1 esté funcionando (API en localhost:8000)

**¿Qué versión de Python usar?**
Python 3.10 o superior.

**¿Puedo usar librerías adicionales?**
Sí, documéntalas en `requirements.txt`.

**¿Qué pasa si no completo todas las partes?**
Entrega lo que tengas. Es mejor una parte bien hecha que tres incompletas.

**¿Dónde están los detalles de cada parte?**
En el README.md de cada carpeta (parte1, parte2, parte3).

---

¡Buena suerte! 🚀
