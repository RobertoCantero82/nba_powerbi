# importo el módulo estático de equipos de nba_api, no hace falta llamar a ningún endpoint online
from nba_api.stats.static import teams
# importo pandas para construir la tabla final
import pandas as pd
# importo os para crear la carpeta de salida si hace falta
import os

# defino la carpeta donde voy a guardar la tabla de equipos
carpeta_salida = "../data/raw"

# creo la carpeta si todavía no existe
os.makedirs(carpeta_salida, exist_ok=True)

# obtengo la lista completa de equipos de la nba, viene como lista de diccionarios
lista_equipos = teams.get_teams()

# convierto la lista de diccionarios directamente en un dataframe de pandas
df_equipos = pd.DataFrame(lista_equipos)

# me quedo solo con las columnas que necesito para la dimensión equipo
df_equipos = df_equipos[["id", "full_name", "abbreviation", "nickname", "city", "state"]]

# renombro las columnas a nombres más claros para power bi
df_equipos = df_equipos.rename(columns={
    "id": "ID_EQUIPO",
    "full_name": "NOMBRE_COMPLETO",
    "abbreviation": "ABREVIATURA",
    "nickname": "APODO",
    "city": "CIUDAD",
    "state": "ESTADO",
})

# construyo la ruta completa del archivo de salida
ruta_salida = os.path.join(carpeta_salida, "dim_equipos.csv")

# guardo la tabla de equipos como csv, sin la columna de índice
df_equipos.to_csv(ruta_salida, index=False)

# aviso por consola de cuántos equipos he guardado y dónde
print(f"guardados {len(df_equipos)} equipos en {ruta_salida}")

# aviso de que la conferencia y división no vienen en este endpoint estático
print("aviso: conferencia y división no vienen en este endpoint, las añado a mano más adelante si el dashboard las necesita")
