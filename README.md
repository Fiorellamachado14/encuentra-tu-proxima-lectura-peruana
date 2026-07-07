# Encuentra tu próxima lectura peruana

Aplicación interactiva desarrollada con Python y Streamlit para recomendar publicaciones peruanas registradas en el dataset de Depósito Legal de la Biblioteca Nacional del Perú.

## ¿Qué hace la aplicación?

La app funciona como una encuesta interactiva. El usuario selecciona:

- Temática de interés
- Formato de lectura
- Rango de páginas
- Departamento

A partir de esas respuestas, el sistema filtra el dataset y recomienda una publicación peruana que coincide con los criterios elegidos.

Además, la aplicación incluye:

- Visualizaciones interactivas del dataset
- Gráficos por departamento, temática, formato y número de páginas
- Búsqueda automática de portadas mediante Google Books
- Portada genérica cuando no se encuentra una imagen disponible
- Comentario explicativo sobre por qué la publicación podría interesarle al usuario

## Archivos del proyecto

- `app.py`: código principal de la aplicación en Streamlit.
- `libros_peru.csv`: dataset utilizado para las recomendaciones.
- `requirements.txt`: librerías necesarias para ejecutar el proyecto.
- `README.md`: descripción general del proyecto.

## Librerías utilizadas

- Streamlit
- Pandas
- Plotly
- Requests

## Cómo ejecutar el proyecto localmente

Primero instala las librerías necesarias:

```bash
pip install -r requirements.txt
```

Luego ejecuta la aplicación:

```bash
streamlit run app.py
```

## Fuente de datos

El proyecto utiliza el dataset de Depósito Legal de publicaciones peruanas de la Biblioteca Nacional del Perú, disponible en la Plataforma Nacional de Datos Abiertos.

## Proyecto académico

Trabajo desarrollado para el curso de Comunicación y Programación.
