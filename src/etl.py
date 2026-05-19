from pathlib import Path
from datetime import datetime
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = BASE_DIR / "data" / "usuarios.csv"
OUTPUT_DIR = BASE_DIR / "output"
OUTPUT_FILE = OUTPUT_DIR / "mensagens_geradas.csv"


def extract(file_path: Path) -> pd.DataFrame:
    """
    Etapa de Extração:
    Lê os dados dos usuários a partir de um arquivo CSV.
    """

    if not file_path.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {file_path}")

    df = pd.read_csv(file_path, sep=";", encoding="utf-8")

    required_columns = {
        "id",
        "nome",
        "conta",
        "cartao",
        "saldo",
        "limite_cartao",
    }

    missing_columns = required_columns - set(df.columns)

    if missing_columns:
        raise ValueError(f"Colunas ausentes no CSV: {missing_columns}")

    return df


def gerar_mensagem_personalizada(usuario: pd.Series) -> str:
    """
    Simula a geração de uma mensagem personalizada para cada cliente.

    No notebook original do desafio, esta etapa poderia usar uma IA generativa.
    Aqui, para evitar dependência de API externa, a mensagem é gerada com regras
    simples em Python, mantendo o foco no fluxo ETL.
    """

    nome = str(usuario["nome"]).split()[0]
    saldo = float(usuario["saldo"])
    limite_cartao = float(usuario["limite_cartao"])

    if saldo < 500:
        return (
            f"Olá, {nome}! Percebemos que seu saldo está baixo. "
            f"Que tal organizar seus gastos da semana e acompanhar sua conta com mais frequência?"
        )

    if limite_cartao >= 5000:
        return (
            f"Olá, {nome}! Você possui um bom limite disponível no cartão. "
            f"Use seu crédito com planejamento para manter sua saúde financeira em dia."
        )

    return (
        f"Olá, {nome}! Continue acompanhando sua conta e utilizando nossos serviços "
        f"para melhorar ainda mais sua organização financeira."
    )


def transform(df: pd.DataFrame) -> pd.DataFrame:
    """
    Etapa de Transformação:
    Trata os dados e adiciona uma mensagem personalizada para cada usuário.
    """

    df_transformado = df.copy()

    df_transformado["nome"] = df_transformado["nome"].astype(str).str.strip().str.title()

    df_transformado["saldo"] = pd.to_numeric(
        df_transformado["saldo"],
        errors="coerce",
    ).fillna(0)

    df_transformado["limite_cartao"] = pd.to_numeric(
        df_transformado["limite_cartao"],
        errors="coerce",
    ).fillna(0)

    df_transformado["mensagem"] = df_transformado.apply(
        gerar_mensagem_personalizada,
        axis=1,
    )

    df_transformado["data_processamento"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return df_transformado


def load(df: pd.DataFrame, output_file: Path) -> None:
    """
    Etapa de Carregamento:
    Salva os dados transformados em um novo arquivo CSV.
    """

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    df.to_csv(output_file, sep=";", index=False, encoding="utf-8")

    print(f"Arquivo gerado com sucesso em: {output_file}")


def main() -> None:
    print("Iniciando processo ETL...")

    usuarios = extract(INPUT_FILE)
    print("Extração concluída.")

    usuarios_transformados = transform(usuarios)
    print("Transformação concluída.")

    load(usuarios_transformados, OUTPUT_FILE)
    print("Carregamento concluído.")

    print("Processo ETL finalizado com sucesso!")


if __name__ == "__main__":
    main()
