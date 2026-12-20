from __future__ import annotations

import argparse
from datetime import datetime
import json
from pathlib import Path
import numpy as np
import pandas as pd

COLUNAS_OBRIGATORIAS = {
    "pedido_id",
    "data_pedido",
    "produto",
    "categoria",
    "quantidade",
    "preco_unitario",
    "status",
}


def rodar(descricao: str, explicacao: str, expr: str, ns: dict) -> None:
    """Imprime o contexto didático, o comando exato e o resultado da expressão."""
    builtins_seguros = {"len": len, "round": round, "min": min, "max": max, "type": type}
    print(f"\n=== {descricao} ===")
    print(f"# Por que usar: {explicacao}")
    print(f">>> {expr}")
    print(eval(expr, {"__builtins__": builtins_seguros}, ns))


def resolver_pasta_base() -> Path:
    destino_dsa = Path(r"C:\DSA\Cap09\Meus-Documentos\projeto_ecommerce")
    if destino_dsa.parent.exists():
        return destino_dsa
    return Path("projeto_ecommerce")


def gerar_bruto_lab(caminho_bruto: Path) -> Path:
    """Cria o CSV bruto do laboratório (mesmos 12 registros do meu_projeto4.ipynb)."""
    caminho_bruto.parent.mkdir(parents=True, exist_ok=True)
    if caminho_bruto.exists():
        return caminho_bruto

    dados_brutos = pd.DataFrame({
        "pedido_id": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 102, 111],
        "data_pedido": [
            "2026-12-01", "2026-12-01", "2026-12-01", "2026-12-02",
            "2026-12-02", "2026-12-03", "2026-12-03", "2026-12-04",
            "2026-12-04", "2026-12-05", "2026-12-01", "2026-12-05",
        ],
        "produto": [
            "Mouse Sem Fio", "Teclado Mecânico", "Livro Python", "Cadeira Gamer",
            "Fone Bluetooth", "Monitor 24", "Livro SQL", "Hub USB-C",
            "Mouse Sem Fio", "Webcam HD", "Teclado Mecânico", "Monitor 24",
        ],
        "categoria": [
            "Eletrônicos", "Eletrônicos", "Livros", "Móveis",
            "Eletrônicos", "Eletrônicos", "Livros", "Eletrônicos",
            "Eletrônicos", "Eletrônicos", "Eletrônicos", "Eletrônicos",
        ],
        "quantidade": [2, 1, 3, 1, None, 1, 2, 4, 1, 1, 1, 2],
        "preco_unitario": [
            "89,90", "350.00", "75,00", "1290,00",
            "199,90", "950,00", "68,00", "99999,00",
            "89,90", None, "350.00", "950,00",
        ],
        "status": [
            "Entregue", "Entregue", "Entregue", "Pendente",
            "Entregue", "Cancelado", "Entregue", "Entregue",
            None, "Entregue", "Entregue", "Pendente",
        ],
    })
    dados_brutos.to_csv(caminho_bruto, index=False, encoding="utf-8")
    return caminho_bruto


def ler_csv_flexivel(caminho: Path) -> pd.DataFrame:
    """Lê CSV em padrão EUA (,) ou PT-BR (;) sem quebrar na ingestão."""
    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")
    primeira_linha = caminho.read_text(encoding="utf-8-sig", errors="replace").splitlines()[0]
    sep = ";" if primeira_linha.count(";") > primeira_linha.count(",") else ","
    decimal = "," if sep == ";" else "."
    return pd.read_csv(caminho, sep=sep, decimal=decimal, encoding="utf-8-sig")


def parse_ajustes_pedido(itens: list[str] | None, tipo_alvo: str) -> dict[int, float | int]:
    """Converte '108:129.90' ou '105:1' em {pedido_id: valor}."""
    ajustes: dict[int, float | int] = {}
    for item in itens or []:
        if ":" not in item:
            raise ValueError(f"Ajuste inválido '{item}'. Use formato pedido_id:valor (ex.: 108:129.90).")
        pedido_str, valor_str = item.split(":", 1)
        pedido_id = int(pedido_str.strip())
        valor = (
            int(valor_str.strip())
            if tipo_alvo == "int"
            else float(valor_str.strip().replace(",", "."))
        )
        ajustes[pedido_id] = valor
    return ajustes

def parse_preco_br_e_us(serie: pd.Series) -> pd.Series:
    """Converte preços com vírgula BR, ponto US ou milhar+decimal sem destruir centavos."""
    if pd.api.types.is_numeric_dtype(serie):
        return pd.to_numeric(serie, errors="coerce").astype("Float64")

    s = serie.astype("string").str.strip()
    tem_virgula = s.str.contains(",", na=False)
    tem_ponto = s.str.contains(r"\.", regex=True, na=False)

    caso_ambos = s.str.replace(".", "", regex=False).str.replace(",", ".", regex=False)
    caso_virgula = s.str.replace(",", ".", regex=False)

    padronizado = s.where(~(tem_virgula & tem_ponto), caso_ambos)
    padronizado = padronizado.where(~(tem_virgula & ~tem_ponto), caso_virgula)

    return pd.to_numeric(padronizado, errors="coerce").astype("Float64")


def limpar_e_auditar(
    df_raw: pd.DataFrame,
    fator_outlier: float = 3.0,
    quantil_ref: float = 0.90,
    usar_iqr_fallback: bool = True,
) -> tuple[pd.DataFrame, dict]:
    faltantes = COLUNAS_OBRIGATORIAS - set(df_raw.columns)
    if faltantes:
        raise ValueError(f"Colunas obrigatórias ausentes: {sorted(faltantes)}")

    df_dedup = df_raw.drop_duplicates(subset=["pedido_id"], keep="first").copy()

    # 1. Trata preco_unitario DEPOIS de carregar e deduplicar
    preco_num = parse_preco_br_e_us(df_dedup["preco_unitario"])

    # 2. Auditoria de outliers em cima do Float64 já normalizado
    limite_q = float(preco_num.quantile(quantil_ref)) * fator_outlier if preco_num.notna().any() else 0.0
    mask_q = preco_num.gt(limite_q).fillna(False)

    if usar_iqr_fallback and preco_num.notna().sum() >= 4:
        q1 = float(preco_num.quantile(0.25))
        q3 = float(preco_num.quantile(0.75))
        limite_iqr = q3 + 3.0 * (q3 - q1)
        mask_outlier = (mask_q | preco_num.gt(limite_iqr).fillna(False)).to_numpy()
        limite_efetivo = min(limite_q, limite_iqr) if limite_q > 0 else limite_iqr
    else:
        mask_outlier = mask_q.to_numpy()
        limite_efetivo = limite_q

    df_limpo = df_dedup.assign(
        data_pedido=lambda d: pd.to_datetime(d["data_pedido"], errors="coerce"),
        produto=lambda d: d["produto"].astype("string").str.strip(),
        categoria=lambda d: d["categoria"].astype("string").str.strip(),
        quantidade=lambda d: pd.to_numeric(d["quantidade"], errors="coerce").astype("Int64"),
        preco_unitario=preco_num,
        status=lambda d: d["status"].fillna("Pendente").astype("string").str.strip(),
        flag_outlier_preco=np.select(
            [preco_num.isna().to_numpy(), mask_outlier],
            ["Sem preço", "Sim"],
            default="Não",
        ),
        receita_bruta=lambda d: d["quantidade"] * d["preco_unitario"],
    )

    auditoria = {
        "linhas_brutas": int(len(df_raw)),
        "linhas_limpas": int(len(df_limpo)),
        "duplicatas_removidas": int(len(df_raw) - len(df_dedup)),
        "datas_invalidas_nat": int(df_limpo["data_pedido"].isna().sum()),
        "limite_preco_efetivo": round(float(limite_efetivo), 2),
        "qtd_outliers": int((df_limpo["flag_outlier_preco"] == "Sim").sum()),
        "qtd_sem_receita": int(df_limpo["receita_bruta"].isna().sum()),
    }
    return df_limpo, auditoria


def validar_round_trip(
    df_esperado: pd.DataFrame,
    caminho_csv: Path,
    caminho_cenarios: Path,
) -> dict:
    """Confere round-trip dos CSVs PT-BR após exportação."""
    df_check = pd.read_csv(
        caminho_csv, sep=";", decimal=",", encoding="utf-8-sig"
    ).assign(
        data_pedido=lambda d: pd.to_datetime(d["data_pedido"], errors="coerce"),
        quantidade=lambda d: pd.to_numeric(d["quantidade"], errors="coerce").astype("Int64"),
        preco_unitario=lambda d: pd.to_numeric(d["preco_unitario"], errors="coerce").astype("Float64"),
        receita_bruta=lambda d: pd.to_numeric(d["receita_bruta"], errors="coerce").astype("Float64"),
    )
    assert df_check.shape == df_esperado.shape, f"Shape divergente: {df_check.shape} vs {df_esperado.shape}"
    assert df_check["pedido_id"].is_unique, "pedido_id duplicado após round-trip"
    assert str(df_check["quantidade"].dtype) == "Int64"
    assert str(df_check["preco_unitario"].dtype) == "Float64"

    cenarios_check = pd.read_csv(
        caminho_cenarios, sep=";", decimal=",", encoding="utf-8-sig", index_col="Cenario"
    )
    assert {"Pedidos_com_Receita", "Receita_Total_R$", "Delta_vs_Oficial_R$"}.issubset(
        cenarios_check.columns
    )
    return {"status": "OK", "linhas_reimportadas": int(len(df_check))}


def executar_projeto4_completo(
    caminho_entrada: Path,
    pasta_saida: Path,
    ajustes_preco: dict[int, float] | None = None,
    ajustes_qtd: dict[int, int] | None = None,
    fator_outlier: float = 3.0,
    gerar_graficos: bool = True,
) -> None:
    """Executa Passo 1, Passo 2, auditoria de outlier, simulações what-if, Passo 3 e round-trip."""
    pasta_saida.mkdir(parents=True, exist_ok=True)
    df_raw = ler_csv_flexivel(caminho_entrada)
    df_limpo, auditoria = limpar_e_auditar(df_raw, fator_outlier=fator_outlier)

    # Passo 2 — Base oficial sem outlier
    df_oficial = df_limpo.loc[
        df_limpo["receita_bruta"].notna() & (df_limpo["flag_outlier_preco"] != "Sim")
    ].copy()
    df_outliers = df_limpo.loc[
        df_limpo["receita_bruta"].notna() & (df_limpo["flag_outlier_preco"] == "Sim")
    ].copy()

    faturamento_total = float(df_oficial["receita_bruta"].sum())
    faturamento_entregue = float(
        df_oficial.loc[df_oficial["status"] == "Entregue", "receita_bruta"].sum()
    )
    faturamento_pendente = float(
        df_oficial.loc[df_oficial["status"] == "Pendente", "receita_bruta"].sum()
    )
    inflacao_outlier = float(df_outliers["receita_bruta"].sum())

    receita_categoria = (
        df_oficial.groupby("categoria", dropna=False)
        .agg(
            Pedidos_Validos=("pedido_id", "count"),
            Unidades=("quantidade", "sum"),
            Receita_Total=("receita_bruta", "sum"),
        )
        .assign(
            Pct_Receita=lambda d: (d["Receita_Total"] / d["Receita_Total"].sum() * 100).round(1)
            if d["Receita_Total"].sum() > 0
            else 0.0
        )
        .sort_values("Receita_Total", ascending=False)
    )

    top5_quantidade = (
        df_oficial.groupby("produto", dropna=False)["quantidade"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )
    top5_receita = (
        df_oficial.groupby("produto", dropna=False)["receita_bruta"]
        .sum()
        .sort_values(ascending=False)
        .head(5)
    )

    status_dist = (
        df_limpo["status"]
        .value_counts(dropna=False, normalize=True)
        .mul(100)
        .round(1)
        .rename("Pct_Pedidos")
        .to_frame()
        .assign(Qtd_Pedidos=df_limpo["status"].value_counts(dropna=False).values)
    )

    serie_diaria = (
        df_oficial.groupby("data_pedido", dropna=False)
        .agg(
            Pedidos_Validos=("pedido_id", "count"),
            Receita_Diaria=("receita_bruta", "sum"),
        )
        .sort_index()
    )

    # Simulações what-if em cópias isoladas (nunca mutam df_limpo)
    df_sim_108 = df_limpo.copy()
    for pedido_id, preco in (ajustes_preco or {}).items():
        df_sim_108.loc[df_sim_108["pedido_id"] == pedido_id, "preco_unitario"] = preco
    df_sim_108["receita_calc"] = df_sim_108["quantidade"] * df_sim_108["preco_unitario"]

    df_sim_108_105 = df_sim_108.copy()
    for pedido_id, qtd in (ajustes_qtd or {}).items():
        df_sim_108_105.loc[df_sim_108_105["pedido_id"] == pedido_id, "quantidade"] = qtd
    df_sim_108_105["receita_calc"] = df_sim_108_105["quantidade"] * df_sim_108_105["preco_unitario"]

    receita_bruta_tipada = float(df_limpo["receita_bruta"].dropna().sum())
    receita_sim_a = float(df_sim_108["receita_calc"].dropna().sum())
    receita_sim_b = float(df_sim_108_105["receita_calc"].dropna().sum())

    resumo_cenarios = pd.DataFrame(
        {
            "Pedidos_com_Receita": [
                int(df_limpo["receita_bruta"].notna().sum()),
                int(df_oficial["receita_bruta"].notna().sum()),
                int(df_sim_108["receita_calc"].notna().sum()),
                int(df_sim_108_105["receita_calc"].notna().sum()),
            ],
            "Receita_Total_R$": [
                round(receita_bruta_tipada, 2),
                round(faturamento_total, 2),
                round(receita_sim_a, 2),
                round(receita_sim_b, 2),
            ],
            "Delta_vs_Oficial_R$": [
                round(receita_bruta_tipada - faturamento_total, 2),
                0.0,
                round(receita_sim_a - faturamento_total, 2),
                round(receita_sim_b - faturamento_total, 2),
            ],
        },
        index=[
            "0. Bruto tipado (inclui outlier)",
            "1. Base oficial (exclui outlier)",
            "2. Simulação A (ajustes de preço)",
            "3. Simulação B (preço + quantidade)",
        ],
    )

    kpis_resumo = pd.DataFrame(
        {
            "Valor_R$": [
                round(receita_bruta_tipada, 2),
                round(faturamento_total, 2),
                round(faturamento_entregue, 2),
                round(faturamento_pendente, 2),
                round(inflacao_outlier, 2),
            ]
        },
        index=[
            "Bruto tipado",
            "Oficial válido (sem outlier)",
            "Entregue (sem outlier)",
            "Pendente em risco (sem outlier)",
            "Inflação por outlier",
        ],
    )

    # Passo 3 — Exportação CSV PT-BR
    caminho_csv_limpo = pasta_saida / "vendas_limpas_excel_br.csv"
    caminho_csv_cenarios = pasta_saida / "cenarios_vendas_excel_br.csv"
    df_limpo.to_csv(caminho_csv_limpo, index=False, sep=";", decimal=",", encoding="utf-8-sig")
    resumo_cenarios.to_csv(
        caminho_csv_cenarios, index=True, index_label="Cenario", sep=";", decimal=",", encoding="utf-8-sig"
    )

    # Gráficos PNG
    png_diaria_nome = ""
    png_status_nome = ""
    if gerar_graficos and not serie_diaria.empty:
        import matplotlib.pyplot as plt

        fig, ax = plt.subplots(figsize=(9, 4))
        ax.plot(
            serie_diaria.index.strftime("%d/%m"),
            serie_diaria["Receita_Diaria"],
            marker="o",
            linewidth=2,
            color="#0f766e",
        )
        ax.set_title("Tendência Diária de Receita Válida (Sem Outlier)")
        ax.set_xlabel("Data do Pedido")
        ax.set_ylabel("Receita (R$)")
        ax.grid(axis="y", linestyle="--", alpha=0.6)
        fig.tight_layout()
        caminho_png_diaria = pasta_saida / "tendencia_diaria_receita.png"
        fig.savefig(caminho_png_diaria, dpi=150)
        plt.close(fig)
        png_diaria_nome = caminho_png_diaria.name

        fig, ax = plt.subplots(figsize=(6, 4.5))
        status_dist["Pct_Pedidos"].plot(kind="bar", ax=ax, color="#3b82f6", edgecolor="#1f2937")
        ax.set_title("Distribuição Percentual do Status de Entrega")
        ax.set_xlabel("Status")
        ax.set_ylabel("% dos Pedidos")
        ax.set_ylim(0, 100)
        ax.tick_params(axis="x", rotation=0)
        ax.grid(axis="y", linestyle="--", alpha=0.6)
        fig.tight_layout()
        caminho_png_status = pasta_saida / "status_entrega_pct.png"
        fig.savefig(caminho_png_status, dpi=150)
        plt.close(fig)
        png_status_nome = caminho_png_status.name

    # Relatório HTML consolidado
    secoes_html = [
        ("KPIs de Receita e Auditoria", kpis_resumo.to_html(border=1)),
        ("Comparativo de Cenários (Auditoria e Simulações)", resumo_cenarios.to_html(border=1, na_rep="0.0")),
        ("Tendência Diária de Vendas", serie_diaria.to_html(border=1, na_rep="0")),
        ("Receita por Categoria", receita_categoria.to_html(border=1, na_rep="0.0")),
        ("Top 5 Produtos por Quantidade", top5_quantidade.to_frame("Unidades").to_html(border=1)),
        ("Top 5 Produtos por Receita", top5_receita.to_frame("Receita_R$").to_html(border=1)),
        ("Status de Entrega (%)", status_dist.to_html(border=1, na_rep="0.0")),
    ]
    blocos = "\n".join(f"<section><h2>{t}</h2>{tab}</section>" for t, tab in secoes_html)
    imgs_html = ""
    if png_diaria_nome and png_status_nome:
        imgs_html = (
            "<h2>Gráficos Gerados</h2>"
            f"<p><img src='{png_diaria_nome}' alt='Tendência diária' style='max-width:720px;'></p>"
            f"<p><img src='{png_status_nome}' alt='Status de entrega' style='max-width:540px;'></p>"
        )
    caminho_html = pasta_saida / "relatorio_ecommerce_eda.html"
    caminho_html.write_text(
        "<!DOCTYPE html><html lang='pt-BR'><head><meta charset='utf-8'>"
        "<title>Relatório EDA — E-commerce</title>"
        "<style>body{font-family:Arial,sans-serif;margin:28px;color:#1f2937;}"
        "section{margin-top:24px;}table{border-collapse:collapse;}"
        "th,td{padding:6px 10px;border:1px solid #d1d5db;text-align:right;}"
        "th:first-child,td:first-child{text-align:left;background:#f9fafb;}"
        "th{background:#f3f4f6;}</style></head><body>"
        f"<h1>Relatório de Vendas — {caminho_entrada.name}</h1>"
        "<p>Base oficial exclui outliers; simulações A e B rodam em cópias isoladas.</p>"
        f"{blocos}{imgs_html}</body></html>",
        encoding="utf-8",
    )

    check_rt = validar_round_trip(df_limpo, caminho_csv_limpo, caminho_csv_cenarios)

    manifesto = {
        "executado_em": datetime.now().isoformat(timespec="seconds"),
        "arquivo_origem": str(caminho_entrada),
        "auditoria": auditoria,
        "ajustes_preco": ajustes_preco or {},
        "ajustes_qtd": ajustes_qtd or {},
        "round_trip": check_rt,
        "arquivos_gerados": sorted(p.name for p in pasta_saida.iterdir() if p.is_file()),
    }
    (pasta_saida / "manifesto_execucao.json").write_text(
        json.dumps(manifesto, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    ns = {
        "auditoria": auditoria,
        "kpis_resumo": kpis_resumo,
        "resumo_cenarios": resumo_cenarios,
        "top5_quantidade": top5_quantidade,
        "top5_receita": top5_receita,
        "check_rt": check_rt,
    }
    rodar("Auditoria do Passo 1", "confirma deduplicação, nulos e outliers.", "auditoria", ns)
    rodar("KPIs do Passo 2", "separa bruto, oficial, entregue, pendente e inflação.", "kpis_resumo", ns)
    rodar("Top 5 por quantidade", "giro de estoque na base oficial.", "top5_quantidade", ns)
    rodar("Top 5 por receita", "itens que puxam o caixa na base oficial.", "top5_receita", ns)
    rodar("Comparativo de cenários", "bruto vs. oficial vs. simulações A e B.", "resumo_cenarios", ns)
    rodar("Round-trip", "valida reimportação CSV PT-BR.", "check_rt", ns)


def construir_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="CLI completo do meu_projeto4.ipynb.")
    sub = parser.add_subparsers(dest="comando")

    p_lab = sub.add_parser("lab", help="Executa o fluxo completo no arquivo do laboratório.")
    p_lab.add_argument("--saida", type=Path, default=None)
    p_lab.add_argument("--preco", nargs="*", default=[], help="Ex.: 108:129.90")
    p_lab.add_argument("--qtd", nargs="*", default=[], help="Ex.: 105:1")
    p_lab.add_argument("--sem-graficos", action="store_true")

    p_sim = sub.add_parser("simular", help="Executa o fluxo completo em outro CSV + simulações.")
    p_sim.add_argument("--arquivo", type=Path, required=True)
    p_sim.add_argument("--saida", type=Path, default=None)
    p_sim.add_argument("--preco", nargs="*", default=[], help="Ex.: 108:129.90")
    p_sim.add_argument("--qtd", nargs="*", default=[], help="Ex.: 105:1")
    p_sim.add_argument("--sem-graficos", action="store_true")
    return parser


def menu_interativo(base_dir: Path) -> None:
    while True:
        print("\n=== E-commerce CLI (meu_projeto4.ipynb) ===")
        print("1 - Rodar fluxo completo do laboratório (vendas_brutas.csv)")
        print("2 - Carregar outro CSV e rodar fluxo completo + simulações")
        print("0 - Sair")
        escolha = input("Escolha (1/2/0): ").strip()

        if escolha == "0":
            print("Saindo do CLI.")
            break
        if escolha == "1":
            bruto = gerar_bruto_lab(base_dir / "vendas_brutas.csv")
            executar_projeto4_completo(
                caminho_entrada=bruto,
                pasta_saida=base_dir / "saida_eda",
                ajustes_preco={108: 129.90},
                ajustes_qtd={105: 1},
            )
        elif escolha == "2":
            caminho = Path(input("Caminho do CSV: ").strip().strip('"'))
            preco_raw = input("Ajustes de preço (ex.: 108:129.90, vazio p/ nenhum): ").strip()
            qtd_raw = input("Ajustes de qtd (ex.: 105:1, vazio p/ nenhum): ").strip()
            executar_projeto4_completo(
                caminho_entrada=caminho,
                pasta_saida=base_dir / "saida_simulacao",
                ajustes_preco=parse_ajustes_pedido(preco_raw.split() if preco_raw else [], "float"),
                ajustes_qtd=parse_ajustes_pedido(qtd_raw.split() if qtd_raw else [], "int"),
            )
        else:
            print("Opção inválida. Use 1, 2 ou 0.")


def main() -> None:
    parser = construir_parser()
    args = parser.parse_args()
    base_dir = resolver_pasta_base()

    if args.comando is None:
        menu_interativo(base_dir)
        return

    if args.comando == "lab":
        bruto = gerar_bruto_lab(base_dir / "vendas_brutas.csv")
        executar_projeto4_completo(
            caminho_entrada=bruto,
            pasta_saida=args.saida or (base_dir / "saida_eda"),
            ajustes_preco=parse_ajustes_pedido(args.preco, "float") or {108: 129.90},
            ajustes_qtd=parse_ajustes_pedido(args.qtd, "int") or {105: 1},
            gerar_graficos=not args.sem_graficos,
        )
    elif args.comando == "simular":
        executar_projeto4_completo(
            caminho_entrada=args.arquivo,
            pasta_saida=args.saida or (base_dir / "saida_simulacao"),
            ajustes_preco=parse_ajustes_pedido(args.preco, "float"),
            ajustes_qtd=parse_ajustes_pedido(args.qtd, "int"),
            gerar_graficos=not args.sem_graficos,
        )


if __name__ == "__main__":
    main()