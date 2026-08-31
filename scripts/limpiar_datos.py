# importo pandas para leer y transformar los csv crudos
import pandas as pd
# importo os para gestionar rutas y crear la carpeta de salida
import os

# defino la carpeta donde están los csv crudos
carpeta_raw = "../data/raw"

# defino la carpeta donde voy a guardar las tablas ya limpias
carpeta_clean = "../data/clean"

# creo la carpeta de salida si todavía no existe
os.makedirs(carpeta_clean, exist_ok=True)

# defino la temporada que estoy procesando, debe coincidir con la usada en extraer_game_logs.py
temporada = "2025-26"

# construyo la ruta del csv de game logs crudo
ruta_game_logs = os.path.join(carpeta_raw, f"game_logs_espanoles_{temporada}.csv")

# compruebo si el archivo de game logs existe antes de intentar leerlo
if os.path.exists(ruta_game_logs):

    # leo el csv crudo de game logs
    df_logs = pd.read_csv(ruta_game_logs)

    # convierto la columna de fecha de texto a formato fecha real
    df_logs["GAME_DATE"] = pd.to_datetime(df_logs["GAME_DATE"])

    # extraigo si el partido fue en casa o fuera mirando si la columna matchup contiene "vs."
    # "vs." indica partido en casa, "@" indica partido fuera
    df_logs["LOCAL_VISITANTE"] = df_logs["MATCHUP"].apply(lambda texto: "local" if "vs." in texto else "visitante")

    # extraigo el equipo rival quedándome con los tres últimos caracteres del matchup
    df_logs["EQUIPO_RIVAL"] = df_logs["MATCHUP"].str[-3:]

    # convierto la columna de victoria/derrota en un texto más claro
    df_logs["RESULTADO"] = df_logs["WL"].map({"W": "victoria", "L": "derrota"})

    # renombro las columnas principales a nombres en español y más claros para power bi
    df_logs = df_logs.rename(columns={
        "Player_ID": "ID_JUGADOR",
        "Game_ID": "ID_PARTIDO",
        "GAME_DATE": "FECHA",
        "MIN": "MINUTOS",
        "PTS": "PUNTOS",
        "REB": "REBOTES",
        "AST": "ASISTENCIAS",
        "STL": "ROBOS",
        "BLK": "TAPONES",
        "TOV": "PERDIDAS",
        "FGM": "TIROS_ANOTADOS",
        "FGA": "TIROS_INTENTADOS",
        "FG3M": "TRIPLES_ANOTADOS",
        "FG3A": "TRIPLES_INTENTADOS",
        "FTM": "LIBRES_ANOTADOS",
        "FTA": "LIBRES_INTENTADOS",
        "PLUS_MINUS": "MAS_MENOS",
    })

    # me quedo solo con las columnas que voy a necesitar en el modelo de power bi
    columnas_finales = [
        "ID_JUGADOR", "NOMBRE_JUGADOR", "ID_PARTIDO", "FECHA", "LOCAL_VISITANTE",
        "EQUIPO_RIVAL", "RESULTADO", "MINUTOS", "PUNTOS", "REBOTES", "ASISTENCIAS",
        "ROBOS", "TAPONES", "PERDIDAS", "TIROS_ANOTADOS", "TIROS_INTENTADOS",
        "TRIPLES_ANOTADOS", "TRIPLES_INTENTADOS", "LIBRES_ANOTADOS", "LIBRES_INTENTADOS",
        "MAS_MENOS",
    ]
    df_logs = df_logs[columnas_finales]

    # guardo la tabla de hechos ya limpia
    ruta_logs_limpio = os.path.join(carpeta_clean, "fact_gamelogs.csv")
    df_logs.to_csv(ruta_logs_limpio, index=False)

    # aviso por consola de que la tabla de hechos se ha guardado bien
    print(f"fact_gamelogs limpia guardada en {ruta_logs_limpio} ({len(df_logs)} filas)")

# si el archivo de game logs no existe, aviso de que hay que ejecutar antes ese script
else:
    print(f"no encuentro {ruta_game_logs}, ejecuta antes extraer_game_logs.py")

# construyo la ruta del csv de dimensión jugador crudo
ruta_dim_jugador = os.path.join(carpeta_raw, "dim_jugadores.csv")

# compruebo si el archivo de dimensión jugador existe antes de copiarlo
if os.path.exists(ruta_dim_jugador):

    # leo el csv crudo de dimensión jugador, en este caso ya viene bastante limpio
    df_dim_jugador = pd.read_csv(ruta_dim_jugador)

    # guardo la copia limpia en la carpeta clean
    ruta_salida = os.path.join(carpeta_clean, "dim_jugadores.csv")
    df_dim_jugador.to_csv(ruta_salida, index=False)

    # aviso por consola de que la dimensión jugador se ha copiado bien
    print(f"dim_jugadores copiada a {ruta_salida} ({len(df_dim_jugador)} filas)")

else:
    print(f"no encuentro {ruta_dim_jugador}, ejecuta antes extraer_game_logs.py")

# construyo la ruta del csv de dimensión equipo crudo
ruta_dim_equipo = os.path.join(carpeta_raw, "dim_equipos.csv")

# compruebo si el archivo de dimensión equipo existe antes de copiarlo
if os.path.exists(ruta_dim_equipo):

    # leo el csv crudo de dimensión equipo
    df_dim_equipo = pd.read_csv(ruta_dim_equipo)

    # guardo la copia limpia en la carpeta clean, esta tabla ya viene lista tal cual
    ruta_salida = os.path.join(carpeta_clean, "dim_equipos.csv")
    df_dim_equipo.to_csv(ruta_salida, index=False)

    # aviso por consola de que la dimensión equipo se ha copiado bien
    print(f"dim_equipos copiada a {ruta_salida} ({len(df_dim_equipo)} filas)")

else:
    print(f"no encuentro {ruta_dim_equipo}, ejecuta antes extraer_equipos.py")

# construyo la ruta del csv de dimensión calendario crudo
ruta_dim_calendario = os.path.join(carpeta_raw, "dim_calendario.csv")

# compruebo si el archivo de dimensión calendario existe antes de copiarlo
if os.path.exists(ruta_dim_calendario):

    # leo el csv crudo de dimensión calendario
    df_dim_calendario = pd.read_csv(ruta_dim_calendario)

    # guardo la copia limpia en la carpeta clean, esta tabla ya viene lista tal cual
    ruta_salida = os.path.join(carpeta_clean, "dim_calendario.csv")
    df_dim_calendario.to_csv(ruta_salida, index=False)

    # aviso por consola de que la dimensión calendario se ha copiado bien
    print(f"dim_calendario copiada a {ruta_salida} ({len(df_dim_calendario)} filas)")

else:
    print(f"no encuentro {ruta_dim_calendario}, ejecuta antes generar_calendario.py")

# aviso final de que ya se puede abrir power bi y cargar las cuatro tablas de /data/clean
print("listo: cuando tengas las cuatro tablas en /data/clean, ábrelas desde power bi con obtener datos > carpeta o archivo de texto/csv")
