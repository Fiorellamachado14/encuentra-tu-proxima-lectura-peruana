# ------------------------------------------------------------
# ENCUENTRA TU PRÓXIMA LECTURA PERUANA
# Proyecto académico de Comunicación y Programación
# Aplicación interactiva desarrollada con Python + Streamlit
# ------------------------------------------------------------

# ------------------------------------------------------------
# 1. IMPORTACIÓN DE LIBRERÍAS
# ------------------------------------------------------------

import unicodedata
import requests
import pandas as pd
import plotly.express as px
import streamlit as st


# ------------------------------------------------------------
# 2. CONFIGURACIÓN GENERAL DE LA PÁGINA
# ------------------------------------------------------------

st.set_page_config(
  page_title="Encuentra tu próxima lectura peruana",
  page_icon="✨",
  layout="wide"
)


# ------------------------------------------------------------
# 3. ESTILOS VISUALES
# ------------------------------------------------------------

st.markdown(
  """
  <style>
  @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

  html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
  }

  .stApp {
    background: linear-gradient(135deg, #fff0f7 0%, #ffe4ef 45%, #fff9fc 100%);
  }

  .hero {
    background: rgba(255, 255, 255, 0.88);
    padding: 42px 48px;
    border-radius: 34px;
    border: 1px solid #ffd3e5;
    box-shadow: 0px 10px 32px rgba(168, 64, 118, 0.12);
    margin-bottom: 32px;
    text-align: center;
  }

  .main-title {
    font-family: 'Poppins', sans-serif;
    font-size: 66px;
    line-height: 1.08;
    font-weight: 800;
    color: #7a2950;
    margin-bottom: 14px;
    letter-spacing: -1.2px;
    text-align: center;
  }

  .subtitle {
    font-family: 'Poppins', sans-serif;
    font-size: 22px;
    color: #8a5570;
    font-weight: 500;
    max-width: 900px;
    margin: auto;
    line-height: 1.6;
    text-align: center;
  }

  .section-card {
    background-color: rgba(255, 255, 255, 0.96);
    padding: 30px;
    border-radius: 26px;
    border: 1px solid #ffd3e5;
    box-shadow: 0px 8px 26px rgba(168, 64, 118, 0.13);
    margin-bottom: 20px;
  }

  .cover-card {
    width: 265px;
    min-height: 380px;
    background: linear-gradient(160deg, #f7b7cf, #e98ab3);
    border-radius: 24px;
    padding: 32px;
    border: 2px solid white;
    box-shadow: 0px 12px 28px rgba(168, 64, 118, 0.22);
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    text-align: center;
  }

  .cover-title {
    font-size: 24px;
    font-weight: 800;
    color: #6d2145;
    line-height: 1.25;
    word-break: break-word;
  }

  .cover-footer {
    margin-top: 35px;
    font-size: 13px;
    letter-spacing: 1px;
    color: #934f70;
    font-weight: 600;
  }

  div.stButton > button:first-child {
    background: linear-gradient(135deg, #ec6dad, #b83270);
    color: white;
    border: none;
    border-radius: 18px;
    padding: 0.85rem 1.35rem;
    font-weight: 800;
    font-size: 18px;
    box-shadow: 0px 7px 20px rgba(184, 50, 112, 0.25);
  }

  div.stButton > button:first-child:hover {
    background: linear-gradient(135deg, #f47eb9, #c13f7d);
    color: white;
    border: none;
    transform: translateY(-1px);
  }

  h1, h2, h3 {
    color: #573145;
    font-family: 'Poppins', sans-serif;
  }

  .stSelectbox label {
    color: #573145 !important;
    font-weight: 700 !important;
  }

  .metric-box {
    background-color: rgba(255,255,255,0.92);
    padding: 18px;
    border-radius: 20px;
    border: 1px solid #ffd3e5;
    text-align: center;
    box-shadow: 0px 5px 16px rgba(168, 64, 118, 0.10);
  }

  .footer {
    color: #8a5570;
    font-size: 14px;
  }
  </style>
  """,
  unsafe_allow_html=True
)


# ------------------------------------------------------------
# 4. FUNCIONES DE LIMPIEZA Y NORMALIZACIÓN
# ------------------------------------------------------------

def limpiar_texto(texto):
  """
  Limpia valores vacíos o nulos del dataset.
  """
  if pd.isna(texto) or str(texto).strip().lower() == "nan":
    return "No registrado"
  return str(texto).strip()


def normalizar_texto(texto):
  """
  Convierte texto a minúsculas y elimina tildes para buscar palabras clave.
  """
  texto = limpiar_texto(texto).lower()
  texto = unicodedata.normalize("NFD", texto)
  texto = "".join(char for char in texto if unicodedata.category(char) != "Mn")
  return texto


def ordenar_departamentos(lista_departamentos):
  """
  Ordena los departamentos alfabéticamente, pero coloca LIMA primero.
  """
  departamentos = sorted([d for d in lista_departamentos if d != "LIMA"])
  if "LIMA" in lista_departamentos:
    return ["LIMA"] + departamentos
  return departamentos


# ------------------------------------------------------------
# 5. CLASIFICACIÓN TEMÁTICA
# ------------------------------------------------------------

def clasificar_tematica(titulo):
  """
  Clasifica cada publicación según palabras clave encontradas en el título.
  Esta clasificación permite convertir el dataset en una encuesta amigable.
  """
  t = normalizar_texto(titulo)

  if any(p in t for p in ["salud", "mental", "psicologia", "bienestar", "medicina", "atencion", "cuidado"]):
    return "Salud y bienestar"

  if any(p in t for p in ["cuento", "cuentos", "poema", "poesia", "novela", "relato", "literatura", "canto", "verso", "narrativa"]):
    return "Literatura"

  if any(p in t for p in ["historia", "peru", "memoria", "bicentenario", "patrimonio", "tradicion", "identidad", "cultura"]):
    return "Historia y cultura"

  if any(p in t for p in ["matematica", "comunicacion", "ciencia", "tecnologia", "docente", "educacion", "aprendizaje", "guia", "metodo", "didactica", "escuela", "apa"]):
    return "Educación"

  if any(p in t for p in ["nino", "nina", "infantil", "primaria", "inicial", "3 anos", "4 anos", "5 anos"]):
    return "Infantil"

  if any(p in t for p in ["arte", "cine", "musica", "danza", "fotografia", "teatro", "visual", "escuchar", "escucharte"]):
    return "Arte y cultura visual"

  if any(p in t for p in ["turismo", "aventura", "viaje", "camino", "ruta", "rutas", "pais de aventuras"]):
    return "Turismo y viajes"

  if any(p in t for p in ["empresa", "economia", "gestion", "negocio", "marketing", "finanza", "emprendimiento", "administracion"]):
    return "Negocios y economía"

  return "General"


# ------------------------------------------------------------
# 6. GENERACIÓN DE COMENTARIOS DE RECOMENDACIÓN
# ------------------------------------------------------------

def tipo_extension(paginas):
  """
  Describe la extensión de la publicación según su número de páginas.
  """
  if paginas < 50:
    return "breve, ideal para leer rápido o revisar como introducción al tema"
  if paginas <= 150:
    return "de extensión media, útil para profundizar sin que sea una lectura pesada"
  return "amplia, pensada para una lectura más completa y detallada"


def generar_comentario_recomendacion(libro):
  """
  Genera una mini reseña según pistas del título.
  """
  titulo = limpiar_texto(libro["titulo"])
  t = normalizar_texto(titulo)
  paginas = int(libro["paginas"])
  extension = tipo_extension(paginas)

  ideas = []

  if "salud mental" in t or "mental" in t:
    ideas.append("Esta publicación parece abordar la salud mental desde una perspectiva de acompañamiento, atención o bienestar emocional.")
  if "migrante" in t:
    ideas.append("También sugiere un enfoque social relacionado con experiencias migrantes, lo que puede aportar una mirada humana y comunitaria.")
  if "lgtb" in t or "lgbt" in t:
    ideas.append("Además, incorpora una mirada sobre diversidad e inclusión, temas muy relevantes para la comunicación contemporánea.")
  if "herramienta" in t or "guia" in t or "metodo" in t:
    ideas.append("Por su título, parece funcionar como una guía práctica o material de consulta.")
  if "arte" in t or "escucharte" in t or "visual" in t or "cine" in t or "musica" in t:
    ideas.append("El título la vincula con el arte, la cultura o los recursos expresivos como formas de comunicación.")
  if "historia" in t or "memoria" in t or "patrimonio" in t:
    ideas.append("El título sugiere una relación con memoria, historia o patrimonio cultural.")
  if "cuento" in t or "poesia" in t or "novela" in t or "relato" in t:
    ideas.append("Puede ser una publicación con una dimensión literaria o creativa, ideal para una lectura más sensible o narrativa.")
  if "educacion" in t or "docente" in t or "aprendizaje" in t or "escuela" in t:
    ideas.append("Su contenido parece orientarse al aprendizaje, la enseñanza o el trabajo educativo.")
  if "turismo" in t or "aventura" in t or "viaje" in t:
    ideas.append("La publicación parece invitar a conocer lugares, rutas o experiencias vinculadas al viaje y al territorio.")
  if "empresa" in t or "negocio" in t or "marketing" in t or "gestion" in t:
    ideas.append("El título la acerca a temas de gestión, emprendimiento o economía aplicada.")

  if not ideas:
    ideas.append("Por su título, esta publicación puede funcionar como una entrada interesante a un tema específico dentro de la producción editorial peruana reciente.")

  comentario = " ".join(ideas)
  comentario += f" Además, tiene {paginas} páginas, por lo que es una lectura {extension}."

  return comentario


# ------------------------------------------------------------
# 7. BÚSQUEDA DE PORTADAS
# ------------------------------------------------------------

def buscar_portada_google_books(titulo):
  """
  Busca una portada real en Google Books.
  Si no encuentra coincidencias, devuelve None.
  """
  try:
    url = "https://www.googleapis.com/books/v1/volumes"
    parametros = {"q": titulo, "maxResults": 1}
    respuesta = requests.get(url, params=parametros, timeout=5)

    if respuesta.status_code == 200:
      data = respuesta.json()
      if "items" in data:
        info = data["items"][0].get("volumeInfo", {})
        imagenes = info.get("imageLinks", {})
        return imagenes.get("thumbnail") or imagenes.get("smallThumbnail")
  except Exception:
    return None

  return None


def recortar_titulo(titulo, limite=90):
  """
  Recorta títulos muy largos para la portada genérica.
  """
  titulo = limpiar_texto(titulo)
  if len(titulo) <= limite:
    return titulo
  return titulo[:limite].rstrip() + "..."


# ------------------------------------------------------------
# 8. CARGA DEL DATASET
# ------------------------------------------------------------

@st.cache_data
def cargar_datos():
  """
  Carga el dataset oficial de Depósito Legal.
  El CSV no tiene encabezados, por eso las columnas se leen por posición.
  """
  df = pd.read_csv(
    "libros_peru.csv",
    sep=";",
    header=None,
    encoding="utf-8-sig"
  )

  df = df.rename(columns={
    2: "titulo",
    5: "sector",
    6: "paginas",
    8: "formato",
    10: "departamento",
    11: "provincia",
    12: "distrito",
    17: "autor"
  })

  df = df[[
    "titulo",
    "sector",
    "paginas",
    "formato",
    "departamento",
    "provincia",
    "distrito",
    "autor"
  ]]

  df = df.dropna(subset=["titulo", "paginas", "formato", "departamento"])
  df["paginas"] = pd.to_numeric(df["paginas"], errors="coerce")
  df = df.dropna(subset=["paginas"])

  for columna in ["titulo", "sector", "formato", "departamento", "provincia", "distrito", "autor"]:
    df[columna] = df[columna].apply(limpiar_texto)

  df["tematica"] = df["titulo"].apply(clasificar_tematica)
  df = df.drop_duplicates(subset=["titulo", "autor", "paginas"])

  return df


df = cargar_datos()


# ------------------------------------------------------------
# 9. ENCABEZADO PRINCIPAL
# ------------------------------------------------------------

st.markdown(
  """
  <div class="hero">
    <div class="main-title">Encuentra tu próxima lectura peruana</div>
    <div class="subtitle">
      Descubre publicaciones peruanas según tus intereses, tu tiempo de lectura y tu región favorita.
    </div>
  </div>
  """,
  unsafe_allow_html=True
)


# ------------------------------------------------------------
# 10. ENCUESTA INTERACTIVA
# ------------------------------------------------------------

st.subheader("Cuestionario de lectura")

col1, col2, col3, col4 = st.columns(4)

with col1:
  tematica = st.selectbox(
    "¿Qué temática te interesa?",
    sorted(df["tematica"].unique())
  )

with col2:
  formato = st.selectbox(
    "¿Qué formato prefieres?",
    sorted(df["formato"].unique())
  )

with col3:
  rango_paginas = st.selectbox(
    "¿Qué tan larga quieres la lectura?",
    [
      "Lectura corta: menos de 50 páginas",
      "Lectura media: 50 a 150 páginas",
      "Lectura larga: más de 150 páginas"
    ]
  )

with col4:
  departamentos_ordenados = ordenar_departamentos(df["departamento"].dropna().unique())
  departamento = st.selectbox(
    "¿De qué departamento?",
    departamentos_ordenados
  )

boton = st.button("✨ Recomiéndame un libro")

st.divider()


# ------------------------------------------------------------
# 11. FILTRADO DE DATOS
# ------------------------------------------------------------

df_filtrado = df[
  (df["tematica"] == tematica) &
  (df["formato"] == formato) &
  (df["departamento"] == departamento)
]

if rango_paginas == "Lectura corta: menos de 50 páginas":
  df_filtrado = df_filtrado[df_filtrado["paginas"] < 50]
elif rango_paginas == "Lectura media: 50 a 150 páginas":
  df_filtrado = df_filtrado[(df_filtrado["paginas"] >= 50) & (df_filtrado["paginas"] <= 150)]
else:
  df_filtrado = df_filtrado[df_filtrado["paginas"] > 150]


# ------------------------------------------------------------
# 12. RESULTADO DE LA RECOMENDACIÓN
# ------------------------------------------------------------

if boton:
  st.subheader("Tu recomendación")

  st.markdown(
    f"""
    <div class="metric-box">
    Se encontraron <b>{len(df_filtrado)}</b> publicaciones que coinciden con tu encuesta.
    </div>
    """,
    unsafe_allow_html=True
  )

  st.write("")

  if df_filtrado.empty:
    st.warning(
      "No encontramos una publicación con esas características. "
      "Prueba cambiando la temática, el formato, el departamento o el rango de páginas."
    )
  else:
    libro = df_filtrado.sample(1).iloc[0]
    portada = buscar_portada_google_books(libro["titulo"])

    col_portada, col_info = st.columns([1, 2])

    with col_portada:
      if portada:
        st.image(portada, caption="Portada encontrada en Google Books", width=265)
      else:
        st.markdown(
          f"""
          <div class="cover-card">
            <div class="cover-title">{recortar_titulo(libro["titulo"])}</div>
            <div class="cover-footer">Edición peruana</div>
          </div>
          """,
          unsafe_allow_html=True
        )

    with col_info:
      st.markdown('<div class="section-card">', unsafe_allow_html=True)

      st.markdown(f"## {limpiar_texto(libro['titulo'])}")
      st.write(f"**Autor/a:** {limpiar_texto(libro['autor'])}")
      st.write(f"**Temática aproximada:** {limpiar_texto(libro['tematica'])}")
      st.write(f"**Formato:** {limpiar_texto(libro['formato'])}")
      st.write(f"**Número de páginas:** {int(libro['paginas'])}")
      st.write(f"**Departamento:** {limpiar_texto(libro['departamento'])}")
      st.write(f"**Provincia:** {limpiar_texto(libro['provincia'])}")
      st.write(f"**Distrito:** {limpiar_texto(libro['distrito'])}")
      st.write(f"**Sector:** {limpiar_texto(libro['sector'])}")

      st.markdown("### ¿Por qué podría interesarte?")
      st.write(generar_comentario_recomendacion(libro))

      st.markdown('</div>', unsafe_allow_html=True)


# ------------------------------------------------------------
# 13. VISUALIZACIONES INTERACTIVAS
# ------------------------------------------------------------

st.divider()
st.subheader("Exploración visual del dataset")

color_sequence = ["#e85d9e", "#f7a8c8", "#b83270", "#ffd1e3", "#8c2f5b", "#f58fbd"]

col_g1, col_g2 = st.columns(2)

with col_g1:
  datos_departamento = df["departamento"].value_counts().head(10).reset_index()
  datos_departamento.columns = ["Departamento", "Cantidad"]

  fig1 = px.bar(
    datos_departamento,
    x="Departamento",
    y="Cantidad",
    title="Top 10 departamentos con más publicaciones",
    text="Cantidad",
    color_discrete_sequence=["#e85d9e"]
  )
  fig1.update_traces(textposition="outside")
  fig1.update_layout(
    xaxis_title="Departamento",
    yaxis_title="Cantidad de publicaciones",
    plot_bgcolor="rgba(255,255,255,0)",
    paper_bgcolor="rgba(255,255,255,0)"
  )
  st.plotly_chart(fig1, use_container_width=True)

with col_g2:
  datos_tematica = df["tematica"].value_counts().reset_index()
  datos_tematica.columns = ["Temática", "Cantidad"]

  fig2 = px.pie(
    datos_tematica,
    names="Temática",
    values="Cantidad",
    title="Publicaciones según temática aproximada",
    color_discrete_sequence=color_sequence
  )
  fig2.update_layout(paper_bgcolor="rgba(255,255,255,0)")
  st.plotly_chart(fig2, use_container_width=True)

col_g3, col_g4 = st.columns(2)

with col_g3:
  datos_formato = df["formato"].value_counts().reset_index()
  datos_formato.columns = ["Formato", "Cantidad"]

  fig3 = px.bar(
    datos_formato,
    x="Formato",
    y="Cantidad",
    title="Cantidad de publicaciones por formato",
    text="Cantidad",
    color_discrete_sequence=["#b83270"]
  )
  fig3.update_traces(textposition="outside")
  fig3.update_layout(
    xaxis_title="Formato",
    yaxis_title="Cantidad de publicaciones",
    plot_bgcolor="rgba(255,255,255,0)",
    paper_bgcolor="rgba(255,255,255,0)"
  )
  st.plotly_chart(fig3, use_container_width=True)

with col_g4:
  fig4 = px.histogram(
    df,
    x="paginas",
    nbins=25,
    title="Distribución de publicaciones por número de páginas",
    color_discrete_sequence=["#f58fbd"]
  )
  fig4.update_layout(
    xaxis_title="Número de páginas",
    yaxis_title="Cantidad de publicaciones",
    plot_bgcolor="rgba(255,255,255,0)",
    paper_bgcolor="rgba(255,255,255,0)"
  )
  st.plotly_chart(fig4, use_container_width=True)


# ------------------------------------------------------------
# 14. TABLA DE RESULTADOS FILTRADOS
# ------------------------------------------------------------

with st.expander("Ver publicaciones que coinciden con tu encuesta"):
  if df_filtrado.empty:
    st.write("No hay resultados con los filtros actuales.")
  else:
    st.dataframe(df_filtrado, use_container_width=True)


# ------------------------------------------------------------
# 15. PIE DE PÁGINA
# ------------------------------------------------------------

st.divider()
st.markdown(
  '<p class="footer">Proyecto académico de Comunicación y Programación. Fuente: Dataset de Depósito Legal de la Biblioteca Nacional del Perú.</p>',
  unsafe_allow_html=True
)
