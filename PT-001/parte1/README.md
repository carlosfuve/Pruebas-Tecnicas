# Parte 1: Clasificación Semántica de Emails

## Introducción

Como Científico de Datos, desempeñarás un papel clave en el apoyo al equipo de Atención al Cliente. Tu tarea para esta parte de la prueba técnica será crear un sistema de clasificación de textos que categorice los correos electrónicos de los clientes. Esto ayudará a agilizar el manejo de consultas y preocupaciones de los clientes.

---

## Objetivo

Desarrollar un clasificador que divida los correos electrónicos de los clientes en categorías significativas para ayudar al equipo de Atención al Cliente a gestionar y responder de manera más efectiva.

---

## Pasos a Seguir

### 1. Definir Categorías

Define las categorías apropiadas basándote en los datos proporcionados. Asegúrate de que sean equilibradas entre ser demasiado generales y demasiado específicas.

### 2. Preparación de Datos

Trabajarás con tres tablas en la base de datos:

- **`clientes`**: Contiene información sobre los clientes
- **`emails`**: Compilación de correos electrónicos de clientes
- **`impagos`**: Subconjunto de clientes que no deseamos analizar debido a su estado de cuenta moroso

**IMPORTANTE:** Asegúrate de que los correos de clientes con impagos sean filtrados en tu análisis.

### 3. Desarrollar Pipeline

Tienes libertad para usar las herramientas y librerías que consideres oportunas para desarrollar tu pipeline de clasificación.

---

## Entorno de Desarrollo

### Configuración del Entorno

Esta parte de la prueba se desarrolla dentro del directorio **`parte1`**.

1. **Levantar los servicios:**

```bash
docker compose up
```

Este comando levanta dos servicios:
- **Base de datos MySQL** con los datos precargados
- **Aplicación Python** que implementarás

2. **Modificar el entorno:**

Eres libre de modificar el `Dockerfile` del servicio `app` para añadir las herramientas y utilidades que necesites. También puedes modificar el fichero `compose.yaml` si lo necesitas.

### Estructura de Archivos

```
parte1/
├── compose.yaml         # Configuración Docker Compose
├── mysql/
│   └── init.sql         # Script de inicialización de BD
├── app/
│   ├── Dockerfile       # Dockerfile (modificable)
│   └── main.py          # Tu implementación aquí
├── API_SPECIFICATION.md # Especificación del endpoint
└── README.md            # Este archivo
```

---

## Desarrollo del Sistema de Clasificación

En la subcarpeta `./parte1/app`, encontrarás un archivo `main.py`. Tu tarea será:

### 1. Crear una API REST

Implementa un endpoint que cumpla con la especificación definida en `API_SPECIFICATION.md`.

**Endpoint:** `POST /classify-email`

El endpoint debe:
- Recibir los datos de un email (client_id, sent_date, email_body)
- Verificar si el cliente tiene impagos
- Si tiene impagos, devolver `403 Forbidden` con `{"error": "Client has outstanding debts"}`
- Si no tiene impagos, clasificar el email y devolver `200 OK` con `{"category": "spam"}`

Consulta `API_SPECIFICATION.md` para más detalles sobre el formato de request/response.

### 2. Integrar tu Pipeline

Integra el código adicional y cualquier recurso necesario para que la pipeline de clasificación funcione correctamente:

- Conexión a la base de datos
- Carga y preprocesamiento de datos
- Modelo de clasificación
- Lógica de negocio (filtrado de impagos)

---

## Entregables

Debes entregar la carpeta `parte1` con:

1. **Código fuente completo**
   - `main.py` con la implementación de la API
   - Cualquier archivo adicional necesario (modelos, utilidades, etc.)
   - `Dockerfile` modificado si has añadido dependencias

2. **Archivo `requirements.txt`**
   - Con todas las dependencias Python necesarias

3. **Archivo CSV con predicciones**
   - Nombre: `predicciones.csv`
   - Dos columnas: `id`, `category`
   - Cada fila corresponde a un email de la base de datos
   - Formato ejemplo:
     ```csv
     id,category
     1,support
     2,billing
     3,contracts
     ...
     ```

---

## Notas Importantes

- **Categorías de ejemplo:** Las categorías mencionadas en la Parte 2 son completamente irrelevantes para esta parte. No te bases en ellas, ya que son ejemplos meramente ilustrativos de otra tarea.

- **Filtrado de impagos:** Los clientes con impagos no deben ser clasificados por el sistema. El endpoint debe retornar `403 Forbidden` para estos casos.

- **Libertad de implementación:** Puedes usar cualquier biblioteca o framework Python que consideres apropiado (scikit-learn, transformers, FastAPI, Flask, etc.).

- **Base de datos:** La conexión a MySQL está disponible en la red Docker. Puedes acceder desde el contenedor `app` usando:
  - Host: `db`
  - Puerto: `3306`
  - Database: `atc`
  - User: `root`
  - Password: `root`

---

## Criterios de Evaluación

Tu solución será evaluada según:

1. **Calidad de las categorías definidas** - Relevancia y granularidad apropiada
2. **Precisión del clasificador** - Capacidad de categorizar correctamente
3. **Calidad del código** - Estructura, legibilidad, buenas prácticas
4. **Implementación de la API** - Cumplimiento de la especificación
5. **Manejo de casos especiales** - Filtrado de impagos, validaciones
6. **Documentación** - Claridad en comentarios si añades instrucciones adicionales
