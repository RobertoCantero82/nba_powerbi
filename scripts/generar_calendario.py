# importo pandas para construir la tabla de calendario
import pandas as pd
# importo os para crear la carpeta de salida si hace falta
import os

# defino la carpeta donde voy a guardar la tabla de calendario
carpeta_salida = "../data/raw"

# creo la carpeta si todavía no existe
os.makedirs(carpeta_salida, exist_ok=True)

# defino la fecha de inicio del rango de calendario, un poco antes del arranque de temporada
fecha_inicio = "2025-10-01"

# defino la fecha de fin del rango de calendario, cubriendo dos temporadas para poder comparar
fecha_fin = "2027-07-31"

# genero una fecha por cada día entre inicio y fin
rango_fechas = pd.date_range(start=fecha_inicio, end=fecha_fin, freq="D")

# creo el dataframe base a partir del rango de fechas
df_calendario = pd.DataFrame({"FECHA": rango_fechas})

# añado el año de cada fecha
df_calendario["ANIO"] = df_calendario["FECHA"].dt.year

# añado el número de mes de cada fecha
df_calendario["MES"] = df_calendario["FECHA"].dt.month

# añado el nombre del mes en español
nombres_mes = {
    1: "enero", 2: "febrero", 3: "marzo", 4: "abril",
    5: "mayo", 6: "junio", 7: "julio", 8: "agosto",
    9: "septiembre", 10: "octubre", 11: "noviembre", 12: "diciembre",
}
df_calendario["NOMBRE_MES"] = df_calendario["MES"].map(nombres_mes)

# añado el día de la semana en español
nombres_dia = {
    0: "lunes", 1: "martes", 2: "miércoles", 3: "jueves",
    4: "viernes", 5: "sábado", 6: "domingo",
}
df_calendario["DIA_SEMANA"] = df_calendario["FECHA"].dt.weekday.map(nombres_dia)

# defino una función que calcula a qué temporada nba pertenece una fecha
# la temporada nba empieza en octubre y termina en junio del año siguiente
def calcular_temporada(fecha):
    # si el mes es octubre, noviembre o diciembre, la temporada empieza ese mismo año
    if fecha.month >= 10:
        anio_inicio = fecha.year
    # si el mes es de enero a septiembre, la temporada empezó el año anterior
    else:
        anio_inicio = fecha.year - 1
    # construyo el string de temporada en el formato que usa la nba, por ejemplo 2026-27
    anio_fin_corto = str(anio_inicio + 1)[-2:]
    return f"{anio_inicio}-{anio_fin_corto}"

# aplico la función a cada fecha para crear la columna de temporada
df_calendario["TEMPORADA"] = df_calendario["FECHA"].apply(calcular_temporada)

# marco con true o false si la fecha cae en el rango típico de playoffs, de abril a junio
df_calendario["ES_PLAYOFFS"] = df_calendario["MES"].isin([4, 5, 6])

# construyo la ruta completa del archivo de salida
ruta_salida = os.path.join(carpeta_salida, "dim_calendario.csv")

# guardo la tabla de calendario como csv, sin la columna de índice
df_calendario.to_csv(ruta_salida, index=False)

# aviso por consola de cuántas filas he guardado y dónde
print(f"guardadas {len(df_calendario)} fechas en {ruta_salida}")

# aviso de que el flag de playoffs es aproximado y se puede ajustar más adelante con fechas reales
print("aviso: ES_PLAYOFFS es una aproximación por mes, la puedo afinar con fechas oficiales de playoffs más adelante")
