"""Tests de misiones/indice.json: el orden de las misiones que lee el
motor. Sin red."""

import json
import re
from pathlib import Path

from validador.paquete import TIPOS

MISIONES = Path(__file__).resolve().parent.parent / "misiones"


def _entradas():
    indice = json.loads((MISIONES / "indice.json").read_text(encoding="utf-8"))
    assert indice["formato"] == 1
    return indice["misiones"]


def test_cada_entrada_tiene_titulo_y_un_tipo_conocido():
    for entrada in _entradas():
        assert entrada["titulo"].strip()
        assert entrada["tipo"] in TIPOS


def test_el_motor_y_el_validador_conocen_los_mismos_tipos():
    paquete, dibujos = ((MISIONES.parent / "juego" / f).read_text(encoding="utf-8") for f in ("paquete.js", "dibujos.js"))
    bloque = paquete.split("export const TIPOS = {")[1].split("\n};")[0]
    assert tuple(re.findall(r"^  (\w+):", bloque, re.M)) == TIPOS
    assert [t for t in TIPOS if f"\n  {t}: svg(" not in dibujos] == []


def test_el_indice_y_los_paquetes_coinciden():
    con_paquete = [e for e in _entradas() if e["id"] is not None]
    ids = [e["id"] for e in con_paquete]
    assert len(ids) == len(set(ids))
    assert set(ids) == {c.name for c in MISIONES.iterdir() if c.is_dir()}
    for entrada in con_paquete:
        mision = json.loads((MISIONES / entrada["id"] / "mision.json").read_text(encoding="utf-8"))
        assert (entrada["titulo"], entrada["tipo"]) == (mision["titulo"], mision["tipo"])


def test_las_misiones_sin_paquete_van_al_final():
    # Una misión después de un hueco no se podría destrabar nunca.
    listas = [e["id"] is not None for e in _entradas()]
    assert listas == sorted(listas, reverse=True)
