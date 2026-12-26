"""Tests de la entrada `python -m validador`. Sin red: corre el módulo
en un subproceso sobre archivos temporales."""

import json
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent


def _correr(ruta):
    return subprocess.run(
        [sys.executable, "-m", "validador", str(ruta)],
        cwd=RAIZ,
        capture_output=True,
        text=True,
    )


def _paso():
    return {
        "pista_narrada": "Bip ve algo brillante.",
        "opciones": [{"texto": f"opción {i}", "devolucion": f"dato real {i}"} for i in range(3)],
        "indice_correcto": 1,
    }


def _guion():
    return {
        "tarjeta_mision": "Hoy buscamos un satélite.",
        "pasos": [_paso(), _paso()],
        "resolucion": "Lo encontramos.",
        "bitacora": "Un dato curioso.",
        "hechos_categoricos": ["Un satélite da vueltas alrededor de un planeta"],
    }


def _guardar(tmp_path, contenido):
    ruta = tmp_path / "guion.json"
    ruta.write_text(contenido, encoding="utf-8")
    return ruta


def test_guion_valido_sale_con_0(tmp_path):
    resultado = _correr(_guardar(tmp_path, json.dumps(_guion())))
    assert resultado.returncode == 0
    assert "guion válido" in resultado.stdout


def test_guion_invalido_sale_con_error_y_muestra_los_errores(tmp_path):
    guion = _guion()
    del guion["resolucion"]
    resultado = _correr(_guardar(tmp_path, json.dumps(guion)))
    assert resultado.returncode != 0
    assert "el guion no tiene la forma esperada" in resultado.stdout
    assert "'resolucion' falta" in resultado.stdout


def test_archivo_inexistente_sale_con_error(tmp_path):
    resultado = _correr(tmp_path / "no-existe.json")
    assert resultado.returncode != 0
    assert "No encontré el archivo" in resultado.stdout


def test_json_roto_sale_con_error(tmp_path):
    resultado = _correr(_guardar(tmp_path, "{ esto no es JSON"))
    assert resultado.returncode != 0
    assert "no es un JSON válido" in resultado.stdout


def test_paquete_valido_sale_con_0():
    resultado = _correr("misiones/foto-satelite")
    assert resultado.returncode == 0
    assert "paquete válido" in resultado.stdout


def test_paquete_invalido_sale_con_error(tmp_path):
    carpeta = tmp_path / "misiones" / "mision-vacia"
    carpeta.mkdir(parents=True)
    resultado = _correr(carpeta)
    assert resultado.returncode != 0
    assert "falta mision.json" in resultado.stdout
    assert "falta hechos.json" in resultado.stdout
