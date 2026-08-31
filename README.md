# NBA Storylines

![NBA Storylines](assets/banner_nba_powerbi.png)

Dashboard de Power BI sobre la NBA centrado en jugadores españoles y europeos, con narrativas de temporada generadas mediante medidas DAX dinámicas.

## Objetivo

Ir más allá de un dashboard de estadísticas al uso: convertir los datos partido a partido en historias legibles (rachas, tendencias, comparativas), con un eje editorial centrado en el rendimiento de jugadores españoles y europeos en la NBA.

## Estructura del repositorio

```
nba_powerbi/
├── data/
│   ├── raw/       datos crudos descargados con nba_api
│   └── clean/     datos limpios y listos para cargar en Power BI
├── scripts/       extracción y limpieza de datos en Python
├── powerbi/       narrativa_nba.pbix, el archivo del dashboard
├── docs/          NBA_Storylines_Informe_Inicial.md (plan y modelo de datos original)
└── assets/        capturas de pantalla para portfolio
```

## Fuente de datos

Estadísticas oficiales de la NBA obtenidas con la librería `nba_api` (Python), centradas en el quinteto español actual (Santi Aldama, Hugo González, Baba Miller, Aday Mara, Sergio de Larrea) y una selección de estrellas europeas (Doncic, Jokic, Giannis, Wembanyama, Sabonis, Porzingis, Wagner, Schröder).

## Modelo de datos

Esquema en estrella:

- **Tabla de hechos**: `fact_gamelogs` (grano: un jugador, un partido).
- **Dimensiones**: `dim_jugadores` (con nacionalidad y flag de español), `dim_equipos`, `dim_calendario`.

## Pipeline de datos (Python)

1. `extraer_equipos.py`: descarga el listado de equipos NBA (datos estáticos).
2. `generar_calendario.py`: genera la tabla de calendario en Python puro, con temporada NBA calculada.
3. `extraer_game_logs.py`: descarga partido a partido de los jugadores seguidos, vía `nba_api`.
4. `limpiar_datos.py`: limpia y traduce las cuatro tablas, dejándolas listas en `/data/clean`.

## Medidas DAX destacadas

- **Medias móviles**: puntos de los últimos 5 y 10 partidos, recalculadas dinámicamente según la fecha de cada punto del gráfico.
- **Detección de rachas**: partidos consecutivos superando un umbral de puntos, con lógica de ranking por fecha.
- **Texto narrativo dinámico**: medida que genera una frase legible ("X lleva N partidos seguidos anotando Y o más puntos") a partir del estado de la racha.
- **Parámetro what-if**: umbral de puntos de la racha, configurable por el usuario con un slider.
- **Parámetro de campo**: selector de métrica (puntos, rebotes, asistencias, robos, tapones) para comparar equipos rivales de forma dinámica.

## Páginas del dashboard

1. **Panorama de liga**: KPIs generales y ranking de puntos totales por equipo rival.
2. **Radar Españoles y Europeos**: narrativa dinámica, comparativa de puntos por partido, evolución con medias móviles.
3. **Explorador de jugador**: ficha individual accesible por drillthrough desde cualquier otra página.
4. **Rachas y Narrativas**: tabla con la racha activa de los 10 jugadores seguidos, ordenada de mayor a menor.
5. **Comparador de Equipos**: gráfico dinámico contra equipos rivales, con selector de métrica y comparación de hasta varias métricas a la vez.

## Estado del proyecto

Funcionalmente completo: modelo de datos, medidas DAX avanzadas y las 5 páginas construidas. Pendiente de theming visual final y de actualizar los datos cuando arranque la temporada 2026-27.

## Autor

Roberto Cantero