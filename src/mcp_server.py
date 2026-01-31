import os

from dotenv import load_dotenv
from fastmcp import FastMCP
from sqlalchemy import create_engine, text

# Carrega as senhas do .env
load_dotenv()

# Cria o servidor MCP
mcp = FastMCP("Meu Banco SQL")

# Pega a URL do banco do .env
DB_URL = os.getenv(
    "DB_URL", "mysql+pymysql://projeto1_user:projeto1_pass@localhost:3306/projeto1_db"
)

# Configura o engine
engine = create_engine(DB_URL)


@mcp.tool()
def query_database(sql_query: str) -> str:
    """
    Executa uma consulta SQL no banco de dados.
    Serve tanto para SELECT (leitura) quanto para INSERT/UPDATE/CREATE (escrita).
    """
    # Segurança básica
    if any(cmd in sql_query.upper() for cmd in ["DROP", "TRUNCATE"]):
        return "Erro: Comandos destrutivos massivos bloqueados por segurança."

    try:
        with engine.connect() as conn:
            result = conn.execute(text(sql_query))

            # O PULO DO GATO: Commit explícito para salvar alterações (INSERT/UPDATE)
            conn.commit()

            # Se for um SELECT ou retornar dados
            if result.returns_rows:
                return str([dict(row._mapping) for row in result])

            # Se for um INSERT/UPDATE
            return f"Sucesso. Linhas afetadas: {result.rowcount}"

    except Exception as e:
        return f"Erro ao executar SQL: {str(e)}"


@mcp.tool()
def list_tables() -> str:
    """Lista todas as tabelas do banco de dados."""
    try:
        with engine.connect() as conn:
            result = conn.execute(text("SHOW TABLES"))
            return str([row[0] for row in result])
    except Exception as e:
        return f"Erro: {str(e)}"


if __name__ == "__main__":
    mcp.run()
