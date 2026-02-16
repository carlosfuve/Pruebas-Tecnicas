## Definición de la API

**Endpoint:** `/classify-email` 

**Método:** `POST` 

**Request Body** (formato **JSON**): 

```json
{ 
  "client_id": integer, 
  "sent_date": string, 
  "email_body": string 
} 
```

- **`client_id`**: Client ID (integer)
- **`sent_date`**: Email sent date and time in format `YYYY-MM-DD HH:MM:SS`
- **`email_body`**: Email body content (string)

---

## Respuestas

### ✅ Clasificación exitosa

**HTTP Status:** `200 OK`

**Response Body:**

```json
{ 
  "category": "spam"
}
```

- **`category`**: Categoría asignada al email (string)

---

### ⛔ Cliente con impagos

**HTTP Status:** `403 Forbidden`

**Response Body:**

```json
{ 
  "error": "Client has outstanding debts"
}
```

- **`error`**: Mensaje descriptivo del error (string)

---

### ❌ Request inválido

**HTTP Status:** `400 Bad Request`

**Response Body:**

```json
{ 
  "error": "Invalid request: missing required field 'client_id'"
}
```

Devuelto cuando:
- Faltan campos requeridos
- Los tipos de datos son incorrectos
- El formato de `sent_date` es inválido

---

### 🔥 Error del servidor

**HTTP Status:** `500 Internal Server Error`

**Response Body:**

```json
{ 
  "error": "Internal server error"
}
```

Devuelto cuando ocurre un error inesperado en el servidor.

---

## Descripción

El endpoint `/classify-email` acepta peticiones `POST` con los datos de un email y devuelve la categoría asignada por el clasificador.

**Flujo de ejecución:**

1. Validar que el request contenga todos los campos requeridos
2. Verificar si el cliente tiene impagos en la base de datos
3. Si tiene impagos, devolver `403 Forbidden`
4. Si no tiene impagos, clasificar el email y devolver `200 OK` con la categoría