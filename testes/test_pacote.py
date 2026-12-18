# -*- coding: utf-8 -*-
"""Testes do pacote preparado: accessions íntegros e CLI importável.
Sem rede: baixar_dados.py não é executado aqui."""
import json
import sys
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))


class TestAccessions(unittest.TestCase):
    def test_36_especies_unicas_mais_2_alternativos(self):
        lista = json.loads((RAIZ / "dados" / "accessions.json").read_text(encoding="utf-8"))
        regs = lista["registros"]
        conjunto = [r for r in regs if r["conjunto"] == "36_especies"]
        self.assertEqual(len(conjunto), 36)
        self.assertEqual(len({r["accession"] for r in regs}), 38)
        self.assertEqual(len({r["especie"] for r in conjunto}), 36)
        for r in conjunto:
            self.assertEqual(len(r["sha256_arquivo"]), 64)


class TestPacoteImportavel(unittest.TestCase):
    def test_api_publica_e_versao(self):
        import luma_genoma_minimax as pacote
        self.assertEqual(pacote.__version__, "0.1.0")
        for nome in ("analisar", "parse_fasta", "minimax", "farejar_qualidade"):
            self.assertTrue(callable(getattr(pacote, nome)))


if __name__ == "__main__":
    unittest.main()
