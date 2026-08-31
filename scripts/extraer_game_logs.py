# importo la librería que conecta con la api de la nba
from nba_api.stats.static import players
# importo el endpoint que me da el game log partido a partido de un jugador
from nba_api.stats.endpoints import playergamelog
# importo pandas para juntar y guardar los datos
import pandas as pd
# importo time para esperar entre peticiones y no saturar la api
import time
# importo os para crear la carpeta de salida si no existe
import os

# defino la temporada que quiero descargar, formato que pide la api
temporada = "2025-26"

# defino el tipo de temporada, puede ser "Regular Season", "Playoffs" o "Pre Season"
tipo_temporada = "Regular Season"

# defino la carpeta donde voy a guardar los csv crudos
carpeta_salida = "../data/raw"

# creo la carpeta de salida si todavía no existe
os.makedirs(carpeta_salida, exist_ok=True)

# defino el diccionario de jugadores a seguir, con su nombre y su nacionalidad
# esto me sirve luego para construir la dimensión jugador con el flag español/europeo
jugadores_objetivo = {
    "Santi Aldama": "España",
    "Hugo Gonzalez": "España",
    "Baba Miller": "España",
    "Aday Mara": "España",
    "Sergio De Larrea": "España",
    "Luka Doncic": "Eslovenia",
    "Nikola Jokic": "Serbia",
    "Giannis Antetokounmpo": "Grecia",
    "Victor Wembanyama": "Francia",
    "Domantas Sabonis": "Lituania",
    "Kristaps Porzingis": "Letonia",
    "Franz Wagner": "Alemania",
    "Dennis Schroder": "Alemania",
}

# creo una lista vacía donde voy a ir guardando el dataframe de cada jugador
lista_dataframes = []

# creo una lista vacía donde voy a ir guardando los datos de cada jugador para la dimensión jugador
lista_dim_jugador = []

# recorro cada nombre y nacionalidad del diccionario de jugadores objetivo
for nombre_jugador, nacionalidad in jugadores_objetivo.items():

    # busco el jugador en el diccionario estático de nba_api por nombre completo
    resultado_busqueda = players.find_players_by_full_name(nombre_jugador)

    # compruebo si la búsqueda no ha encontrado a nadie
    if len(resultado_busqueda) == 0:
        # aviso por consola de que ese jugador no se ha encontrado y paso al siguiente
        print(f"no he encontrado a {nombre_jugador} en el diccionario de jugadores")
        continue

    # cojo el primer resultado de la búsqueda, que suele ser el correcto
    datos_jugador = resultado_busqueda[0]

    # extraigo el id numérico que necesita la api para pedir el game log
    id_jugador = datos_jugador["id"]

    # guardo los datos básicos de este jugador para la dimensión jugador
    lista_dim_jugador.append({
        "ID_JUGADOR": id_jugador,
        "NOMBRE_JUGADOR": nombre_jugador,
        "NACIONALIDAD": nacionalidad,
        "ES_ESPANOL": nacionalidad == "España",
    })

    # aviso por consola de qué jugador estoy descargando ahora mismo
    print(f"descargando game log de {nombre_jugador} (id {id_jugador})")

    # intento hacer la petición, por si la api falla o no hay datos todavía
    try:
        # pido el game log de ese jugador para la temporada y tipo definidos arriba
        peticion = playergamelog.PlayerGameLog(
            player_id=id_jugador,
            season=temporada,
            season_type_all_star=tipo_temporada,
        )

        # convierto la respuesta en un dataframe de pandas
        df_jugador = peticion.get_data_frames()[0]

        # añado una columna con el nombre del jugador para poder identificarlo luego
        df_jugador["NOMBRE_JUGADOR"] = nombre_jugador

        # añado el dataframe de este jugador a la lista general
        lista_dataframes.append(df_jugador)

        # aviso de cuántos partidos he descargado para ese jugador
        print(f"  {len(df_jugador)} partidos descargados")

    # capturo cualquier error para que el script no se pare por un solo jugador
    except Exception as error:
        # aviso por consola del error concreto que ha pasado con ese jugador
        print(f"  error al descargar {nombre_jugador}: {error}")

    # espero un segundo entre peticiones para no saturar la api de la nba
    time.sleep(1)

# compruebo si he conseguido descargar al menos un jugador
if len(lista_dataframes) > 0:

    # junto todos los dataframes de jugadores en uno solo
    df_final = pd.concat(lista_dataframes, ignore_index=True)

    # construyo la ruta completa del archivo de salida
    ruta_salida = os.path.join(carpeta_salida, f"game_logs_espanoles_{temporada}.csv")

    # guardo el dataframe final como csv, sin la columna de índice
    df_final.to_csv(ruta_salida, index=False)

    # aviso por consola de dónde he guardado el archivo final
    print(f"guardado en {ruta_salida} ({len(df_final)} filas en total)")

# si no he conseguido ningún dataframe, aviso de que no hay nada que guardar
else:
    # aviso de que la temporada probablemente todavía no ha empezado
    print("no se ha descargado ningún dato, puede que la temporada aún no haya arrancado")

# compruebo si he conseguido guardar al menos un jugador en la dimensión jugador
if len(lista_dim_jugador) > 0:

    # convierto la lista de diccionarios de la dimensión jugador en un dataframe
    df_dim_jugador = pd.DataFrame(lista_dim_jugador)

    # construyo la ruta completa del archivo de dimensión jugador
    ruta_dim_jugador = os.path.join(carpeta_salida, "dim_jugadores.csv")

    # guardo la dimensión jugador como csv, sin la columna de índice
    df_dim_jugador.to_csv(ruta_dim_jugador, index=False)

    # aviso por consola de dónde he guardado la dimensión jugador
    print(f"guardada dimensión jugador en {ruta_dim_jugador} ({len(df_dim_jugador)} jugadores)")
