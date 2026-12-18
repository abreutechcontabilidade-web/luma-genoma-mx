# -*- coding: utf-8 -*-
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from luma_genoma_minimax import motor as m


class TestParser(unittest.TestCase):
    def test_multilinha_minusculas_e_invalidos_declarados(self):
        regs = m.parse_fasta(">seq1 descrição\nacgt\nACGT\n>seq2\nACGTXXN\n")
        self.assertEqual(len(regs), 2)
        self.assertEqual(regs[0]["sequencia"], "ACGTACGT")
        self.assertEqual(regs[0]["descricao"], "descrição")
        self.assertEqual(regs[1]["caracteres_invalidos"], {"X": 2})
        self.assertEqual(regs[1]["sequencia"], "ACGTN")

    def test_vazio(self):
        self.assertEqual(m.parse_fasta(""), [])


class TestFeaturesConhecidas(unittest.TestCase):
    def _f(self, seq):
        return m.extrair_features(m.parse_fasta(f">x\n{seq}\n")[0])

    def test_gc_e_entropia_a_mao(self):
        f = self._f("ACGT")  # GC 2/4=50%; entropia máxima 2 bits
        self.assertEqual(f["gc_pct"], 50.0)
        self.assertEqual(f["entropia"], 2.0)
        f2 = self._f("AAAA")  # GC 0; entropia 0
        self.assertEqual(f2["gc_pct"], 0.0)
        self.assertEqual(f2["entropia"], 0.0)

    def test_gaps_n(self):
        self.assertEqual(self._f("ACNN")["gaps_n_pct"], 50.0)

    def test_orf_simples(self):
        seq = "ATG" + "AAA" * 30 + "TAA"  # 96 nt, 1 ORF >= 90
        self.assertEqual(self._f(seq)["orf_simples"], 1)
        self.assertEqual(self._f("ATGAAATAA")["orf_simples"], 0)  # curto demais


class TestMinimax(unittest.TestCase):
    def _features(self, seqs):
        return [m.extrair_features(r) for r in m.parse_fasta(seqs)]

    def test_determinismo_duas_rodadas_iguais(self):
        seqs = ">a\n" + "ACGT" * 100 + "\n>b\n" + "GGCC" * 100 + "\n>c\n" + "AAAT" * 100 + "\n"
        r1 = m.minimax(self._features(seqs))
        r2 = m.minimax(self._features(seqs))
        self.assertEqual(r1, r2)

    def test_regressao_sem_ruido_aleatorio(self):
        # Defeito antigo: loss += random.uniform(-0.01, 0.01).
        fonte = Path(m.__file__).read_text(encoding="utf-8")
        self.assertNotIn("import random", fonte)
        self.assertNotIn("random.", fonte)

    def test_empate_para_e_declara(self):
        # Sequências idênticas: discriminação zero -> parar, sem chute.
        seqs = ">a\nACGTACGT\n>b\nACGTACGT\n>c\nACGTACGT\n"
        r = m.minimax(self._features(seqs))
        self.assertEqual(r["decisao"], "parar")
        self.assertIsNone(r["escolha"])

    def test_uma_sequencia_para(self):
        r = m.minimax(self._features(">a\nACGT\n"))
        self.assertEqual(r["decisao"], "parar")

    def test_escolha_explicada(self):
        seqs = ">a\n" + "ACGT" * 100 + "\n>b\n" + "GGCC" * 100 + "\n>c\n" + "AAAT" * 100 + "\n"
        r = m.minimax(self._features(seqs))
        if r["decisao"] == "escolher":
            self.assertIn("Minimax escolheu", r["explicacao"])


class TestRelatorioHash(unittest.TestCase):
    def test_hash_estavel_e_procedencia(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.fasta"
            p.write_text(">a\nACGTACGT\n>b\nGGCCGGCC\n>c\nAAATAAAT\n", encoding="utf-8")
            r1 = m.analisar([p])
            r2 = m.analisar([p])
            self.assertEqual(r1["sha256_relatorio"], r2["sha256_relatorio"])
            self.assertEqual(len(r1["sha256_relatorio"]), 64)
            self.assertIn("sha256_arquivo", r1["procedencia_arquivos"][0])
            json.dumps(r1)  # serializável


class TestQualidadeZbit(unittest.TestCase):
    def test_vermelho_muitos_gaps(self):
        f = m.extrair_features(m.parse_fasta(">x\nACNNNNNNNN\n")[0])
        self.assertEqual(m.farejar_qualidade(f)[0], "vermelho")

    def test_verde_limpo(self):
        f = m.extrair_features(m.parse_fasta(">x\nACGTACGT\n")[0])
        self.assertEqual(m.farejar_qualidade(f)[0], "verde")


if __name__ == "__main__":
    unittest.main()
