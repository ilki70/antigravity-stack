# Antigravity Vibe Stack

> 🚀 **Stack Moderna para Desenvolvimento Python com IA**

Uma stack completa e moderna para desenvolvimento de aplicações Python com integração nativa de IA, banco de dados e ferramentas de produtividade.

## 🛠️ Stack Tecnológica

- **Gerenciamento de Pacotes**: [UV](https://github.com/astral-sh/uv) (Astral) - Substituto moderno do pip/poetry
- **Banco de Dados**: MySQL 8.0 via Docker Container
- **Admin DB**: PHPMyAdmin (localhost:8080)
- **IA Integration**: [Roo Code](https://roocode.com) + [FastMCP](https://fastmcp.com)
- **ORM**: SQLAlchemy (Async) ou SQLModel
- **Configuração**: Variáveis de ambiente (.env)

## 📁 Estrutura do Projeto

```
/
├── src/                    # Código fonte da aplicação
│   ├── llm/               # Lógica de integração com IA
│   ├── prompt_engineering/ # Templates de prompts
│   └── mcp_server.py      # Servidor MCP para acesso ao banco
├── config/                # Configurações do sistema
├── data/                  # Arquivos locais (ignorados no git)
├── tests/                 # Scripts de teste e verificação
├── docker-compose.yml     # Configuração dos containers
├── .env.example          # Template de configuração
├── .clinerules           # Diretrizes do agente IA
└── pyproject.toml        # Configuração do projeto Python
```

## 🚀 Quick Start

### 1. Clone e Prepare o Ambiente

```bash
# Clone o repositório
git clone <seu-repo>
cd <seu-projeto>

# Instale as dependências
uv sync

# Copie o arquivo de configuração
cp .env.example .env
```

### 2. Configure as Credenciais

Edite o arquivo `.env` e substitua os valores `changeme` pelas suas credenciais reais:

```bash
# Exemplo:
DB_NAME=my_project_db
DB_USER=my_user
DB_PASSWORD=my_secure_password
DB_ROOT_PASSWORD=my_root_password
DB_URL=mysql+pymysql://my_user:my_secure_password@localhost:3306/my_project_db
```

### 3. Inicie a Infraestrutura

```bash
# Suba os containers do banco de dados
docker-compose up -d

# Verifique se estão rodando
docker-compose ps
```

### 4. Configure o Roo Code (MCP)

Adicione ao seu `cline_mcp_settings.json`:

```json
{
  "mcpServers": {
    "mysql-local": {
      "command": "uv",
      "args": ["run", "src/mcp_server.py"]
    }
  }
}
```

## 🔧 Comandos Úteis

```bash
# Gerenciamento de dependências
uv add <pacote>          # Adicionar dependência
uv remove <pacote>       # Remover dependência
uv sync                  # Sincronizar ambiente

# Banco de dados
docker-compose up -d     # Subir containers
docker-compose down      # Parar containers
docker-compose logs      # Ver logs

# Desenvolvimento
uv run python src/main.py  # Executar aplicação
```

## 📊 Acesso aos Serviços

- **MySQL**: `localhost:3306`
- **PHPMyAdmin**: http://localhost:8080
- **Credenciais**: Conforme configurado no `.env`

## 🤖 Integração com IA

O projeto inclui integração nativa com IA através do Roo Code e FastMCP:

- **Diretrizes**: Arquivo `.clinerules` contém regras específicas
- **Servidor MCP**: Permite acesso direto ao banco via IA
- **Autonomia**: O agente pode instalar dependências automaticamente

## 🧪 Testes

```bash
# Execute os testes
uv run pytest tests/

# Validação de funcionalidade
uv run python tests/validation.py
```

## 🔒 Segurança

- Arquivo `.env` **NUNCA** deve ser commitado
- Use senhas fortes para produção
- Dados do MySQL são persistidos em `./data/mysql/`
- Logs são ignorados pelo Git

## 📝 Notas de Desenvolvimento

- Sempre use `uv` ao invés de `pip` ou `poetry`
- Conexões com banco **sempre** via variáveis de ambiente
- Commite apenas código, nunca dados ou configurações sensíveis
- Siga as diretrizes do `.clinerules` para interações com IA

---

**Feito com ❤️ para produtividade máxima no desenvolvimento moderno**
