# -*- coding: utf-8 -*-
"""Luma Genoma Minimax — motor de genoma minimax de Ana.

Essência: zbit fareja a qualidade da sequência (verde/amarelo/vermelho) →
minimax decide sob incerteza (pior caso, sem chute; empate para e declara) →
relatório registrado com hash SHA-256.
"""
from .motor import analisar, extrair_features, farejar_qualidade, minimax, parse_fasta

__version__ = "0.1.0"
__all__ = ["analisar", "extrair_features", "farejar_qualidade", "minimax", "parse_fasta", "__version__"]
