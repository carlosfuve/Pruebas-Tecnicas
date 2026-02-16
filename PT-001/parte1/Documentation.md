# Explicación solución

El objetivo de la `parte1` es desarrollar un clasificador de correos mediante una API REST.

El endpoint `POST /classify-email` analiza el contenido de un email y devuelve la categoría correspondiente. La implementación se encuentra en `app/main.py` y sigue el flujo siguiente:

1.  **Validación de entrada:** Se validan los datos recibidos mediante funciones auxiliares ubicadas en `app/utils/validations.py`.
2.  **Comprobación de impagos:** Antes de clasificar, se comprueba si el cliente tiene deudas pendientes. Esta verificación se realiza consultando el modelo `Impago` (tabla 'impagos' en la base de datos). En caso de existir impagos, el email no se clasifica.
3.  **Clasificación:** Si los datos son válidos y el cliente está al corriente de pago, se utiliza un modelo preentrenado para predecir la categoría del email.

La justificación de la elección del modelo y otras decisiones de diseño se detallan en el apartado **Decisiones técnicas**.

Adicionalmente, se ha implementado `classify_emails.py`, un script independiente. 
El script realiza los siguientes pasos:
1.  Obtiene todos los emails almacenados en la base de datos mediante el endpoint `GET /email`.
2.  Envía cada email al endpoint de clasificación `POST /classify-email`.
3.  Recopila las respuestas exitosas y genera un archivo `predicciones.csv` con los identificadores de los emails y las categorías asignadas.

## Flujo iniciación api

Para inicializar la API y sus servicios dependientes, ejecuta:

```bash
docker compose up
```

Este comando levanta los contenedores definidos en `compose.yaml`:
-   **MySQL:** Inicializa la base de datos y ejecuta el script `init.sql`.
-   **App:** Contenedor con la aplicación Flask (`main.py`).

El archivo `main.py` inicializa la aplicación Flask y establece la conexión con la base de datos. Una vez que la API esté activa, estará disponible en `http://localhost:8000`.

## Flujo obtención .csv

Una vez la API iniciada y escuchando el puerto 8000, ejecuta el siguiente comando para generar el archivo de predicciones:

```bash
pip install -r requirements.txt && python classify_emails.py
```

Este comando instala las dependencias necesarias y ejecuta el script que procesa los emails y genera `predicciones.csv`.

## Endpoints

La especificación de `POST /classify-email` se encuentra en el archivo `API_SPECIFICATION.md`. A continuación, se resume el endpoint de obtención de todos losemails.

### GET /email

Devuelve todos los emails almacenados en la base de datos.

**HTTP Status:** `200 OK`

**Response Body:**

```json
{
  "emails": [
    {
      "id": integer,
      "fecha_envio": datetime,
      "client_id": integer,
      "email": string
    }
  ]
}
```

**HTTP Status:** `500 Internal Server Error`

**Response Body:**

```json
{
  "error": "Internal server error"
}
```

# Estructura del proyecto

-   **`app/`**: 
    -   **`main.py`**: Punto de entrada de la aplicación Flask.
    -   **`db/`**:
        -   `database.py`: Configuración e inicialización de SQLAlchemy.
        -   `models/`: Definición de los modelos ORM.
    -   **`model/`**:
        -   `model.py`: Clase que encapsula la carga del modelo y la lógica de predicción.
    -   **`utils/`**:
        -   `validations.py`: Funciones de validación de datos.

-   **`parte1/`**:
    -   **`classify_emails.py`**: Script para procesar la clasificación de emails y generar el archivo `predicciones.csv`.
    -   **`predicciones.csv`**: Archivo de salida generado por el script. Contiene dos columnas: `id` (identificador del email) y `category` (predicción).
    -   **`requirements.txt`**: Dependencias necesarias para ejecutar el script.

# Decisiones técnicas

### Modelo de Clasificación (`model.py`)

**Definición del Problema:**
Dada la diversidad de posibles categorías para el cuerpo del correo y la necesidad de asignar una categoría única, opté por un enfoque de **"Zero-Shot Classification"**. Esto permite clasificar texto en categorías no vistas explícitamente durante el entrenamiento, ofreciendo flexibilidad sin necesidad de un dataset de entrenamiento específico para cada categoría nueva.

**Selección del Modelo:**
Busqué modelos en Hugging Face filtrando por la tarea "Zero-Shot Classification" y que soporten idioma español. Las opciones principales fueron:
-   `Recognai/bert-base-spanish-wwm-cased-xnli`
-   `MoritzLaurer/mDeBERTa-v3-base-mnli-xnli`

Finalmente, opté por el modelo basado en **mDeBERTa** (`MoritzLaurer/mDeBERTa-v3-base-mnli-xnli`). Aunque el lenguaje de los datos en la `parte1` es español, mDeBERTa es un modelo multilingüe con una arquitectura superior a BERT, lo que proporciona mejores resultados y facilita una futura expansión a otros idiomas. El modelo se obtiene mediante la `pipeline` de Transformers para simplificar la inferencia.

### Generación de `predicciones.csv`

Pensé dos enfoques para la generar el csv:

1.  **Tabla bases de datos:** Crear una tabla nueva `class-emails` para almacenar las predicciones directamente. Descarté esta opción porque requería modificar el endpoint `POST` para recibir el id del email, lo cual cambiaría la especificación original. En el hipotético caso de haber modificado la API, hubiera clasificado los emails en una tabla nueva y hubiera generado el csv añadiendo un enpoint get para obtener los datos de la tabla.
2.  **Script (Implementado):** Un script independiente (`classify_emails.py`) que consume la API. Esta solución mantiene la API desacoplada de la lógica de generación de reportes específicos. Aunque se podría haber incluido en el `docker compose` ejecutar el script, decidí mantenerlo independiente para que la clasificación sea una tarea bajo demanda.

### Mejoras futuras

-   **Asincronía en el script:** Actualmente, las llamadas a la API en `classify_emails.py` son síncronas. Con un volumen alto de correos, esto sería ineficiente. Una mejora clave sería implementar llamadas asíncronas (usando `aiohttp` o `asyncio`) para procesar múltiples solicitudes en paralelo y reducir el tiempo total de ejecución.
-   **Testing:** Dado el tiempo disponible, prioricé la funcionalidad y la documentación. En un escenario de producción, sería indispensable añadir tests unitarios y de integración para asegurar la robustez de ambos endpoints.