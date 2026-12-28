from agents import fuentes

HECHOS_ORIGINALES = [
    "Dos: Fobos y Deimos",
    "el volcán más alto del sistema solar",
    "Superficie de hielo con probable océano subterráneo",
    "CONAE opera satélites de observación terrestre propios",
    "Es el único planeta conocido con vida",
    "laboratorio espacial construido entre varios países",
    "dando la vuelta al planeta varias veces por día",
    "Es el único satélite natural de la Tierra",
    "Apolo 11 fue la misión que llevó a los primeros astronautas a caminar sobre la Luna",
]


def test_extraer_tabla_ignora_lineas_fuera_de_la_tabla():
    lineas = [
        "texto antes de la tabla",
        "| Col A | Col B |",
        "| --- | --- |",
        "| uno | dos |",
        "| tres | cuatro |",
        "texto despues de la tabla",
    ]
    filas = fuentes._extraer_tabla(lineas)
    assert filas == [
        {"Col A": "uno", "Col B": "dos"},
        {"Col A": "tres", "Col B": "cuatro"},
    ]


def test_cargar_fuentes_oficiales_row_count_and_fields():
    filas = fuentes._cargar_fuentes_oficiales()
    assert len(filas) == 12
    conae = next(f for f in filas if f["Nombre"] == "CONAE")
    assert conae["Descripción"]


def test_cargar_datos_validados_toma_la_segunda_tabla():
    filas = fuentes._cargar_datos_validados()
    assert filas[0]["Id"] == "marte-radio"
    assert all(fila["Id"] and fila["Fuente"] for fila in filas)
    marte_lunas = next(
        d for d in filas if d["Tema"] == "Marte" and d["Dato"] == "Lunas"
    )
    assert "Fobos" in marte_lunas["Valor"]


def test_construir_catalogo_contiene_marcadores_y_notas():
    catalogo = fuentes.construir_catalogo()
    assert "Fobos" in catalogo
    assert "Deimos" in catalogo
    assert "no_verificable" in catalogo


def test_construir_catalogo_mantiene_los_hechos_originales():
    catalogo = fuentes.construir_catalogo()
    for hecho in HECHOS_ORIGINALES:
        assert hecho in catalogo, f"falta en el catalogo: {hecho!r}"
