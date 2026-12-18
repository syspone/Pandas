"""Funções para carregar as bases de dados do Guia de Pandas.

Fica em notebooks/dados.py, ao lado dos notebooks. Uso em qualquer aula:

    from dados import carregar_vendas
    df_vendas = carregar_vendas()
"""

from pathlib import Path

import pandas as pd

# Pasta Dataset/ calculada a partir deste arquivo, e não da pasta atual:
# notebooks/dados.py -> notebooks/ -> Pandas/ -> Pandas/Dataset
PASTA_DATASET = Path(__file__).resolve().parent.parent / "Dataset"


def carregar_vendas() -> pd.DataFrame:
    """100 mil vendas de produtos de tecnologia (aula 04)."""
    return pd.read_csv(
        PASTA_DATASET / "vendas_tech.csv",
        # O arquivo foi salvo em UTF-8 (acentos como "São Paulo").
        # É o padrão do pandas, mas deixar explícito evita surpresa
        # se alguém abrir o código num Windows ou trocar o arquivo.
        encoding="utf-8",
        # Por padrão o pandas lê o CSV em pedaços e decide o tipo de cada
        # coluna pedaço a pedaço; se um pedaço parece número e outro texto,
        # a coluna sai misturada e aparece o aviso DtypeWarning.
        # Com low_memory=False ele lê cada coluna inteira antes de decidir.
        low_memory=False,
    )


def carregar_gerentes() -> pd.DataFrame:
    """Gerente e meta mensal de cada loja (aula 04)."""
    return pd.read_excel(PASTA_DATASET / "gerentes_lojas.xlsx")


def carregar_gaz_price() -> pd.DataFrame:
    """Preços semanais de combustíveis da ANP, já com as datas convertidas (aulas 02 e 05)."""
    return pd.read_csv(
        PASTA_DATASET / "GazPrice.csv",
        parse_dates=["DATA INICIAL", "DATA FINAL"],
    )


def carregar_pedidos() -> pd.DataFrame:
    """43 pedidos de eletrodomésticos (aula 03)."""
    return pd.read_csv(PASTA_DATASET / "Pedidos.csv")
