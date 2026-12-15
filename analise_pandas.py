import pandas as pd


def analisar_com_pandas(caminho_csv: str = "transacoes.csv") -> pd.DataFrame:
    df = pd.read_csv(caminho_csv, dtype={"id": str, "cliente_id": str, "valor": str})

    df["id_num"] = pd.to_numeric(df["id"], errors="coerce")
    df["cliente_id_limpo"] = df["cliente_id"].fillna("").str.strip()
    df["tipo_limpo"] = df["tipo"].fillna("").str.strip().str.lower()
    df["valor_num"] = pd.to_numeric(
        df["valor"].fillna("").str.strip().str.replace(",", ".", regex=False),
        errors="coerce",
    )
    df["data_dt"] = pd.to_datetime(
        df["data"].fillna("").str.strip(), format="%Y-%m-%d", errors="coerce"
    )

    valido = (
        df["id_num"].notna()
        & (df["id_num"] % 1 == 0)
        & (df["cliente_id_limpo"] != "")
        & (df["tipo_limpo"].isin(["credito", "debito"]))
        & (df["valor_num"].notna())
        & (df["valor_num"] > 0)
        & (df["data_dt"].notna())
    )

    df_limpo = df[valido].copy()
    df_limpo["mes"] = df_limpo["data_dt"].dt.strftime("%Y-%m")
    df_limpo["credito"] = df_limpo["valor_num"].where(df_limpo["tipo_limpo"] == "credito", 0.0)
    df_limpo["debito"] = df_limpo["valor_num"].where(df_limpo["tipo_limpo"] == "debito", 0.0)

    resumo = (
        df_limpo.groupby("mes", as_index=True)
        .agg(
            quantidade=("id_num", "count"),
            total_credito=("credito", "sum"),
            total_debito=("debito", "sum"),
            media=("valor_num", "mean"),
            maior_valor=("valor_num", "max"),
            menor_valor=("valor_num", "min"),
        )
        .round(2)
    )
    resumo["saldo"] = (resumo["total_credito"] - resumo["total_debito"]).round(2)
    return resumo


if __name__ == "__main__":
    print(analisar_com_pandas())
