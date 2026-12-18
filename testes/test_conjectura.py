import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))
from conjectura import features

def test_ir_sintetica():
    # sequência com bloco repetido em reverso-complemento de 200 nt
    import random
    random.seed(7)
    bloco = "".join(random.choice("ACGT") for _ in range(200))
    comp = str.maketrans("ACGT", "TGCA")
    seq = bloco + "A"*50 + bloco.translate(comp)[::-1] + "T"*50
    f = features(seq)
    assert 150 <= f["ir_estimada"] <= 220

def test_relatorio_36_e_graviola():
    d = json.loads((Path(__file__).parent.parent / "relatorios" / "relatorio-conjectura.json").read_text())
    assert d["n_especies"] == 36
    assert d["especies"]["NC_052008.1"]["ir_estimada"] > 55000
    assert d["especies"]["NC_031189.1"]["ir_estimada"] < 22000
