# ------------------------------------------------------
# Clasificar sentimiento de comentarios con OpenAI (1..5)
# 1 = muy negativo | 2 = negativo | 3 = neutro | 4 = positivo | 5 = muy positivo
# Estructura clara y con control de reintentos y pausas.
# Requisitos: pip install openai pandas openpyxl
# ------------------------------------------------------

import time
import pandas as pd
from openai import OpenAI

# ===========================
# 1) CONFIGURACIÓN DE OPENAI
# ===========================
API_KEY = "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"  # ⚠️ pon aquí tu API key de OpenAI
client = OpenAI(api_key=API_KEY)
print("API Key de OpenAI configurada correctamente.")

# Selecciona el modelo. Para clasificación simple basta un modelo rápido.
MODEL_NAME = "gpt-4o-mini"   # puedes usar "gpt-4o-mini" o "gpt-4o"

# ===========================
# 2) CARGA Y PREPARACIÓN DE DATOS
# ===========================
# Lee un CSV con una columna llamada "Comentario".
df = pd.read_csv("ecopetrol2.csv", encoding="utf-8")
print(f"Filas cargadas: {len(df)}")

if "Comentario" not in df.columns:
    raise ValueError("El archivo debe tener la columna 'Comentario'.")

# ===========================
# 3) PARÁMETROS DE PROCESAMIENTO
# ===========================
tamano_grupo = 50          # nº de filas por grupo
pausa_entre_llamadas = 0.0  # pausa corta entre requests
pausa_si_error = 30         # espera si hay error
max_reintentos = 3          # nº de reintentos

valoraciones_totales = []   # acumulador de resultados

# ===========================
# 4) PROCESAMIENTO POR GRUPOS
# ===========================
for inicio in range(0, len(df), tamano_grupo):
    fin = inicio + tamano_grupo
    grupo = df.iloc[inicio:fin].copy()

    print(f"Clasificando comentarios {inicio} a {min(fin, len(df))}...")

    valoraciones = []  # resultados de este grupo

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

        intento = 0
        texto_respuesta = ""

        while intento < max_reintentos:
            try:
                respuesta = client.chat.completions.create(
                    model=MODEL_NAME,
                    messages=[{"role": "user", "content": prompt}],
                    max_tokens=10,
                    temperature=0
                )
                texto_respuesta = respuesta.choices[0].message.content.strip()
                break
            except Exception as e:
                print(f"⚠️ Error: {e}. Esperando {pausa_si_error}s antes de reintentar...")
                time.sleep(pausa_si_error)
                intento += 1
                texto_respuesta = "3"

        # Convertir respuesta a número 1..5
        try:
            n = int(texto_respuesta)
            if n < 1 or n > 5:
                n = 3
        except:
            n = 3

        valoraciones.append(n)

        if pausa_entre_llamadas > 0:
            time.sleep(pausa_entre_llamadas)

    valoraciones_totales.extend(valoraciones)

# ===========================
# 6) SALIDA
# ===========================
df["Valoración"] = valoraciones_totales
df.to_excel("ecopetrol2_valorado.xlsx", index=False)
print("✅ Listo. Archivo guardado como 'ecopetrol_valorado.xlsx' con la columna 'Valoración'.")
