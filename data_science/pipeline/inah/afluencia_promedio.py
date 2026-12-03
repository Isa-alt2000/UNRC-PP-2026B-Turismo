"""Afluencia por recinto y mes: promedio de visitas del INAH y su nivel (baja, media o alta).

Lee datos/procesados/visitas_mensuales.csv (de visitas_mensuales) y escribe
datos/procesados/afluencia_promedio.csv, que copia al backend `copiar_al_backend.py afluencia`.

El promedio usa los años desde ANIO_INICIO, para no mezclar la afluencia de antes de la pandemia.
Los niveles se reparten por terciles entre todos los pares recinto-mes: un recinto con nivel bajo
recibe pocas visitas comparado con los demás, no solo comparado con su propio historial.

Solo los recintos del catálogo que el INAH registra (EQUIVALENCIAS) tienen afluencia; el resto
queda como sin datos en el backend.

Desde data_science/:
    uv run python -m pipeline.inah.afluencia_promedio
"""

import pandas as pd

from config import PROCESADOS

ENTRADA = PROCESADOS / "visitas_mensuales.csv"
SALIDA = PROCESADOS / "afluencia_promedio.csv"
ANIO_INICIO = 2022
NIVELES = ["baja", "media", "alta"]

# clave SIINAH del INAH -> id del catálogo de recintos
EQUIVALENCIAS = {
    2300900: "R0004",  # Museo Regional Michoacano
    2402500: "R0010",  # Museo de Artes e Industrias Populares
    2402600: "R0011",  # Museo de la Estampa, Cuitzeo
    2600400: "R0013",  # Museo Casa de Morelos
    3120047: "R0017",  # Huandacareo
    3120052: "R0015",  # Ihuatzio
    3120091: "R0016",  # San Felipe los Alzati
    3120114: "R0007",  # Tingambato
    3120119: "R0018",  # Tres Cerritos
    3120121: "R0002",  # Tzintzuntzan
    4100015: "R0014",  # Templo de Tupátaro
}


def afluencia_promedio(visitas: pd.DataFrame) -> pd.DataFrame:
    recientes = visitas[
        (visitas["anio"] >= ANIO_INICIO) & visitas["clave_siinah"].isin(EQUIVALENCIAS)
    ].copy()
    recientes["visitas"] = recientes["nacionales"] + recientes["extranjeros"]
    recientes["recinto_id"] = recientes["clave_siinah"].map(EQUIVALENCIAS)

    promedio = (
        recientes.groupby(["recinto_id", "mes"])
        .agg(
            nombre=("recinto", "first"),
            visitas_promedio=("visitas", "mean"),
            anio_inicio=("anio", "min"),
            anio_fin=("anio", "max"),
        )
        .reset_index()
    )
    promedio["visitas_promedio"] = promedio["visitas_promedio"].round().astype(int)
    promedio["nivel"] = pd.qcut(promedio["visitas_promedio"], q=3, labels=NIVELES).astype(str)

    faltan = set(EQUIVALENCIAS.values()) - set(promedio["recinto_id"])
    if faltan:
        raise ValueError(f"Sin visitas desde {ANIO_INICIO}: {', '.join(sorted(faltan))}")
    return promedio.sort_values(["recinto_id", "mes"]).reset_index(drop=True)


def main():
    visitas = pd.read_csv(ENTRADA, encoding="utf-8-sig")
    promedio = afluencia_promedio(visitas)
    promedio.to_csv(SALIDA, index=False, encoding="utf-8")

    limites = promedio.groupby("nivel")["visitas_promedio"].agg(["min", "max"]).loc[NIVELES]
    print(f"{SALIDA}: {len(promedio)} filas, {promedio['recinto_id'].nunique()} recintos")
    for nivel, fila in limites.iterrows():
        print(f"  {nivel}: {fila['min']} a {fila['max']} visitas al mes")


if __name__ == "__main__":
    main()
