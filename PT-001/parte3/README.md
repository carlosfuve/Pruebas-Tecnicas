# Parte 3: Análisis Exploratorio de Datos

## Contexto

El equipo de **** ha estado recopilando datos de tickets de soporte durante varios meses. Necesitan entender mejor los patrones en su operación para optimizar recursos y mejorar la satisfacción del cliente.

## Objetivo

Realizar un análisis exploratorio profundo del dataset de tickets de soporte (`dataset.csv`) para extraer insights accionables que ayuden a mejorar la operación del departamento de atención al cliente.

## Dataset Proporcionado

El archivo `dataset.csv` contiene **100 registros de tickets** de soporte recopilados durante los primeros meses de 2024 (enero-marzo).

**Nota sobre calidad de datos:** El dataset contiene algunos valores faltantes realistas que deberás identificar y manejar apropiadamente durante tu análisis (por ejemplo, algunos tickets sin calificación de satisfacción, o tickets aún abiertos sin fecha de cierre).

El dataset incluye las siguientes columnas:

| Campo | Descripción |
|-------|-------------|
| `ticket_id` | Identificador único del ticket |
| `fecha_creacion` | Timestamp de creación del ticket |
| `fecha_cierre` | Timestamp de cierre del ticket |
| `cliente_id` | ID del cliente |
| `plan` | Plan contratado (Basic, Pro, Enterprise) |
| `categoria` | Tipo de consulta (Tecnico, Facturacion, Consulta, Acceso) |
| `prioridad` | Nivel de prioridad (Baja, Media, Alta, Critica) |
| `tiempo_respuesta_min` | Minutos hasta primera respuesta |
| `tiempo_resolucion_horas` | Horas hasta resolución completa |
| `satisfaccion` | Puntuación del cliente (1-10) |
| `agente_id` | ID del agente asignado |
| `reaberturas` | Número de veces que se reabrió el ticket |


## Preguntas Clave a Responder

Tu análisis debe responder al menos estas preguntas:

1. ¿Qué categorías consumen más tiempo de resolución?
2. ¿Hay diferencias significativas en satisfacción entre planes?
3. ¿Los tickets de alta prioridad se atienden más rápido?

Recomendamos ir más allá de las preguntas clave y sacar otras conclusiones que sean relevantes para la empresa y permitan tomar decisiones para mejorar el servicio y la eficiencia.

## Entregables

Debes entregar un **Jupyter Notebook** (`analisis_tickets.ipynb`) que contenga:

1. **Carga y limpieza de datos**
2. **Análisis exploratorio visual**
3. **Insights accionables**
4. **Código limpio**
