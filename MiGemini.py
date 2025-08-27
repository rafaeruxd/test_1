# ------------------------------------------------------
# Clasificar sentimiento de comentarios con Gemini (1..5)
# 1 = muy negativo | 2 = negativo | 3 = neutro | 4 = positivo | 5 = muy positivo
# Estructura similar a tu ejemplo: secciones claras y grupos por tamaño.
# Requisitos: pip install google-generativeai pandas openpyxl
# ------------------------------------------------------

import time
import pandas as pd
import google.generativeai as genai

# ===========================
# 1) CONFIGURACIÓN DE GEMINI
# ===========================
API_KEY = "AIzaSyDInHqKH8aPNV4Na7qADo0zvTY8t2S-fl4"  # ⚠️ Solo para clase/demos
genai.configure(api_key=API_KEY)
print("API Key configurada correctamente.")

# Seleccionar el modelo (rápido y económico)
MODEL_NAME = "gemini-2.5-flash"
model = genai.GenerativeModel(MODEL_NAME)

# ===========================
# 2) CARGA Y PREPARACIÓN DE DATOS
# ===========================
# Lee un Excel con una columna llamada "Comentario".
# Si usas CSV, cambia a: pd.read_csv("archivo.csv", encoding="utf-8")
df = pd.read_csv("ecopetrol2.csv", encoding="utf-8")   # <-- ajusta el nombre si aplica
print(f"Filas cargadas: {len(df)}")

# Validación mínima
if "Comentario" not in df.columns:
    raise ValueError("El archivo debe tener la columna 'Comentario'.")

# (Opcional) Asegurar tipos si tienes fechas u otras columnas
# if "Fecha" in df.columns:
#     df["Fecha"] = pd.to_datetime(df["Fecha"])

# ===========================
# 3) PARÁMETROS DE PROCESAMIENTO
# ===========================
# Para no exceder cuotas/límites, procesamos en grupos.
tamano_grupo = 50              # nº de filas por grupo (ajústalo a tu gusto)
pausa_entre_llamadas = 0.0      # pausa corta entre requests (en segundos)
pausa_si_429 = 45               # pausa larga si aparece error de cuota (429)
max_reintentos = 3              # nº de reintentos si falla una llamada

valoraciones_totales = []       # aquí acumularemos las valoraciones de todos los grupos

# ===========================
# 4) PROCESAMIENTO POR GRUPOS
# ===========================
for inicio in range(0, len(df), tamano_grupo):
    fin = inicio + tamano_grupo
    grupo = df.iloc[inicio:fin].copy()

    print(f"Clasificando comentarios {inicio} a {min(fin, len(df))}...")

    valoraciones = []  # resultados para este grupo

    # ===========================
    # 5) BUCLE SOBRE CADA COMENTARIO
    # ===========================
    for comentario in grupo["Comentario"].astype(str):
        prompt = f"""
        Califica el SENTIMIENTO del comentario con SOLO un número del 1 al 5.
        1 = muy negativo, 2 = negativo, 3 = neutro, 4 = positivo, 5 = muy positivo.
        No expliques nada, responde únicamente con el número.
        Comentario: "{comentario}"
        """

        # Llamada a Gemini con manejo básico de errores/cuotas
        intento = 0
        texto_respuesta = ""

        while intento < max_reintentos:
            try:
                respuesta = model.generate_content(prompt)
                texto_respuesta = (respuesta.text or "").strip()
                break  # salió bien
            except Exception as e:
                msg = str(e)
                # Si es cuota (429) o similar, esperar y reintentar
                if "429" in msg or "ResourceExhausted" in msg:
                    print("⚠️ Límite de cuota alcanzado. Esperando para reintentar...")
                    time.sleep(pausa_si_429)
                    intento += 1
                    continue
                else:
                    # Otro error: marcamos neutro y seguimos
                    print(f"⚠️ Error no controlado: {e}. Se asigna 3 (neutro).")
                    texto_respuesta = "3"
                    break

        # Convertir respuesta a entero 1..5
        try:
            n = int(texto_respuesta)
            if n < 1 or n > 5:
                n = 3
        except:
            n = 3

        valoraciones.append(n)

        # Pequeña pausa entre llamadas (si quieres ser conservador con la cuota)
        if pausa_entre_llamadas > 0:
            time.sleep(pausa_entre_llamadas)

    # Guardar resultados del grupo
    valoraciones_totales.extend(valoraciones)

# ===========================
# 6) SALIDA: AGREGAR COLUMNA Y GUARDAR
# ===========================
df["Valoración"] = valoraciones_totales
df.to_excel("ecopetrolvalorado.xlsx", index=False)  # también puedes usar .to_csv(...)
print("✅ Listo. Archivo guardado como 'ecopetrol_valorado.xlsx' con la columna 'Valoración'.")
