# NBA Storylines: informe inicial de proyecto

## 1. Resumen ejecutivo

El objetivo es construir un dashboard de Power BI que no se limite a mostrar estadísticas de equipos y jugadores, sino que traduzca esos datos en narrativas de temporada, al estilo de una redacción deportiva de datos. La diferenciación frente a un dashboard NBA "genérico" está en tres decisiones de diseño:

1. Un modelo de datos en estrella con series históricas partido a partido, no solo promedios de temporada.
2. Medidas DAX que generan frases dinámicas (texto narrativo condicional) en lugar de solo números y gráficos.
3. Un eje editorial centrado en jugadores españoles y europeos, que conecta este proyecto con el resto de tu ecosistema (DraftRadar, M.V.P.) sin duplicar su función: aquí no hay modelo predictivo ni IA generativa, hay analítica de negocio pura, que es justo la competencia que este proyecto debe demostrar.

Nombre de trabajo propuesto: **NBA Storylines**.

## 2. Por qué este enfoque demuestra dominio real de Power BI

Un dashboard de "puntos por partido y ranking de equipos" se puede montar en un fin de semana y no diferencia a un candidato. Lo que sí lo hace:

- **Modelado de datos**: esquema en estrella con tabla de hechos a nivel de partido-jugador (game log), no una tabla plana única. Esto obliga a trabajar relaciones, granularidad y tablas de dimensión (jugador, equipo, fecha, temporada).
- **Power Query**: limpieza real de datos (nombres inconsistentes, temporadas con formato distinto, fusión de fuentes), no solo una carga directa de CSV.
- **DAX avanzado**: medidas de inteligencia de tiempo (comparativas interanuales, medias móviles de 5 y 10 partidos), medidas de texto dinámico, parámetros "what-if", variables (`VAR`/`RETURN`) para legibilidad.
- **Interactividad**: drillthrough de equipo a jugador a partido, bookmarks para alternar entre "modo narrativa" y "modo estadístico", tooltips personalizados con mini gráficos.
- **Storytelling visual**: cada página cuenta algo, no es una cuadrícula de tarjetas KPI sin jerarquía.

Este conjunto de decisiones es lo que un reclutador técnico identifica como dominio real de la herramienta, frente a un dashboard hecho siguiendo un tutorial.

## 3. Fuentes de datos

| Fuente | Contenido | Acceso | Notas |
|---|---|---|---|
| `nba_api` (Python) | Estadísticas oficiales de stats.nba.com: box scores, logs de partido, datos avanzados | Gratuita | Ya la conoces por M.V.P.; se reutiliza el conocimiento |
| Kaggle: "NBA Games" / "NBA Player Stats" | Históricos de varias temporadas ya estructurados | Gratuita | Útil para acelerar la carga inicial y no depender solo de la API |
| Basketball-Reference (scraping puntual, respetando términos de uso) | Datos avanzados complementarios (PER, TS%, BPM) si no vienen en las fuentes anteriores | Manual/scraping ligero | Usar con moderación, solo para completar columnas concretas |

Recomendación de flujo: extraer con Python (ya dominas `nba_api` por DraftRadar y M.V.P.), dejar los datos en CSV/Parquet limpios, y que Power Query haga solo la transformación final dentro de Power BI. Así demuestras que sabes separar responsabilidades entre extracción (Python) y modelado/visualización (Power BI), algo que en una entrevista técnica suma mucho.

## 4. Modelo de datos propuesto (esquema en estrella)

**Tabla de hechos:**
- `Fact_GameLogs` (grano: un jugador, un partido): puntos, rebotes, asistencias, robos, tapones, pérdidas, minutos, +/-, tiros de campo intentados/anotados, triples, tiros libres, fecha, id_partido, id_jugador, id_equipo, id_equipo_rival, local/visitante, resultado.

**Tablas de dimensión:**
- `Dim_Jugador`: nombre, posición, nacionalidad, equipo actual, foto (opcional), flag "español/europeo".
- `Dim_Equipo`: nombre, conferencia, división, colores (para theming visual).
- `Dim_Fecha`: calendario estándar con temporada, mes, semana, flag de playoffs.
- `Dim_Temporada`: temporada regular vs playoffs, año.

Esta separación es la que permite hacer comparativas temporada contra temporada, algo imposible de forma limpia con una tabla plana.

## 5. Medidas DAX clave a construir (esto es lo que se evalúa en una entrevista técnica)

- **Medias móviles**: `Puntos últimos 5 partidos`, `Puntos últimos 10 partidos` usando `AVERAGEX` sobre una ventana definida con `TOPN` o `DATESINPERIOD`.
- **Comparativas temporales**: `Var % vs temporada anterior` usando `SAMEPERIODLASTYEAR` o `PARALLELPERIOD`.
- **Rachas**: medida que detecta partidos consecutivos superando un umbral (por ejemplo, dobles-dobles seguidos), usando funciones de iteración y `RANKX`.
- **Texto narrativo dinámico**: medida que devuelve una frase construida con `VAR`/`RETURN` y `SWITCH`, del tipo "Jugador X lleva N partidos seguidos anotando 20+ puntos", que se muestra en una tarjeta de texto. Esta es la pieza más diferencial del proyecto.
- **Parámetro what-if**: por ejemplo, "umbral de racha" configurable por el usuario (3, 5, 10 partidos), para que el dashboard sea interactivo y no estático.
- **Ranking dinámico**: `RANKX` para tablas de líderes estadísticos que se recalculan según los filtros aplicados (temporada, equipo, solo jugadores europeos).

## 6. Estructura de páginas del dashboard

1. **Panorama de liga**: KPIs generales de la temporada en curso, mapa de calor de rendimiento por equipo, filtro global de temporada.
2. **Radar de jugadores españoles y europeos**: página dedicada, con las frases narrativas dinámicas como elemento central, comparativa entre ellos y contra el promedio de su posición.
3. **Explorador de jugador**: al hacer clic en un jugador desde cualquier página (drillthrough), aparece su ficha completa: evolución partido a partido, medias móviles, distribución de tiro.
4. **Rachas y narrativas**: tabla dinámica de rachas activas en la liga, no solo de los jugadores españoles, para mostrar que el motor de detección de rachas es genérico y reutilizable.
5. **Comparador equipo vs equipo**: útil como cierre, con parámetros de campo (field parameters) para elegir qué métrica comparar.

## 7. Plan de trabajo por fases

**Fase 1 (semana 1): datos**
- Extracción con `nba_api` de la temporada en curso y, si es viable, de la temporada anterior para permitir comparativas.
- Limpieza y estructuración en Python (reutilizando tu experiencia de DraftRadar) hasta dejar CSV/Parquet listos por tabla del esquema en estrella.

**Fase 2 (semana 2): modelado en Power BI**
- Carga en Power Query, transformación final, creación de relaciones del esquema en estrella.
- Construcción de la tabla de calendario y validación de granularidad.

**Fase 3 (semana 3): DAX**
- Medidas base (totales, promedios) y luego medidas avanzadas (medias móviles, comparativas temporales, rachas).
- Medida de texto narrativo dinámico, la pieza diferenciadora.

**Fase 4 (semana 4): visualización y storytelling**
- Diseño de las 5 páginas, theming con colores de equipos, bookmarks y tooltips personalizados.
- Drillthrough y navegación entre páginas.

**Fase 5 (cierre): documentación y publicación**
- README técnico explicando el modelo de datos y las medidas DAX más relevantes (para GitHub/portfolio).
- Publicación como informe descargable o captura interactiva, más un post explicando el enfoque narrativo en LinkedIn.

## 8. Checklist técnico para asegurar que el proyecto demuestra dominio real

- [ ] Esquema en estrella, no tabla plana única.
- [ ] Transformaciones no triviales en Power Query (no solo "cargar y listo").
- [ ] Al menos una medida de inteligencia de tiempo (`SAMEPERIODLASTYEAR`, `DATESINPERIOD`, etc.).
- [ ] Al menos una medida con `VAR`/`RETURN` bien comentada en la documentación.
- [ ] Un parámetro what-if funcional.
- [ ] Drillthrough entre al menos dos páginas.
- [ ] Al menos una medida de texto narrativo dinámico.
- [ ] Theming visual coherente (colores de equipos, tipografía cuidada), nada por defecto.

## 9. Próximos pasos inmediatos

1. Confirmar el alcance de temporadas (¿solo temporada actual o también históricas para comparativas?).
2. Extraer y limpiar el primer dataset con `nba_api`.
3. Montar el esquema en estrella vacío en Power BI y validar relaciones antes de escribir ninguna medida.

Cuando quieras, seguimos con el script de extracción en Python o con la construcción del modelo de datos paso a paso.
