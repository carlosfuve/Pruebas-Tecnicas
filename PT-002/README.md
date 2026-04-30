# Prueba Técnica - Software Engineer

## Contexto

Eres parte del equipo de ingeniería de ****. Necesitamos realizar una pequeña integración con la API de Foursquare para identificar los puntos de acceso más cercanos a una ubicación dada, con el fin de optimizar la entrega de paquetes.

> **API Key de Foursquare:** `-------------------------`

La documentación oficial de Foursquare está disponible en:
🔗 [https://docs.foursquare.com/fsq-developers-places/reference/places-api-overview](https://docs.foursquare.com/fsq-developers-places/reference/places-api-overview)

> ⚠️ Utilizar la **Places API (versión nueva, no la deprecada)**.

---

## Estructura de la Prueba

La prueba consta de **3 ejercicios**, que se entregarán de forma progresiva:

| Ejercicio | Descripción |
|-----------|-------------|
| **1** | Consulta a la API de Foursquare |
| **2** | Exposición como endpoint REST |
| **3** | Cálculo de distancia euclídea |

---

## Ejercicio 1: Consulta a la API de Foursquare

Implementar una función que recupere los **10 lugares más cercanos** a las siguientes coordenadas:

📍 `41.39624268234478, 2.150160409597`

**Output esperado:** Una lista impresa con los 10 lugares devueltos por la API.

---

## Ejercicio 2: Endpoint REST

A partir de la función del Ejercicio 1, exponerla como un **endpoint REST local**.

Se debe poder hacer una petición CURL al servidor local de la siguiente forma:

```bash
curl http://localhost:3000/places/
```

Puedes usar el framework que prefieras.

**Output esperado:**
- Un endpoint local que devuelva un **JSON** con la lista de los 10 lugares.
- Si desarrollas una aplicación frontend (React o Vue), renderiza los puntos en pantalla.

---

## Ejercicio 3: Distancia Euclídea

Implementar el cálculo de **distancia euclídea** para ordenar los 10 lugares recuperados por proximidad a las coordenadas dadas.

Foursquare también devuelve la distancia como valor numérico, lo que permite **comparar y verificar** la precisión de tu implementación.

La fórmula a implementar es la versión más simple (no exacta geográficamente):

$$d = \sqrt{(x_2 - x_1)^2 + (y_2 - y_1)^2}$$

**Output esperado:** La lista de los 10 lugares ordenada por distancia euclídea calculada manualmente.

---

## Evaluación

Tu solución será evaluada según los siguientes criterios:

| Criterio | Peso |
|----------|------|
| Funcionalidad correcta | 30% |
| Calidad del código | 25% |
| Documentación y decisiones técnicas | 20% |
| Arquitectura y diseño | 15% |
| Creatividad y mejoras adicionales | 10% |

---

## Preguntas Frecuentes

**¿Qué lenguaje debo usar?**
El que prefieras. Se valorará positivamente el uso de buenas prácticas independientemente del stack.

**¿Qué pasa si no completo todos los ejercicios?**
Entrega lo que tengas. La calidad importa más que la cantidad.

---

¡Buena suerte! 🚀