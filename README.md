# 📝 Gerenciador de Tarefas API (FastAPI + PostgreSQL)

Este é um projeto de estudo de uma API robusta para gerenciamento de tarefas (CRUD), utilizando **FastAPI**, **SQLAlchemy** para o mapeamento objeto-relacional, **PostgreSQL** rodando em **Docker** e **Alembic** para controle de migrações de banco de dados.

## 🚀 Tecnologias Utilizadas

* **Python 3.10+**
* **FastAPI**: Framework web de alta performance.
* **PostgreSQL**: Banco de dados relacional.
* **Docker & Docker Compose**: Conteinerização do banco de dados.
* **SQLAlchemy**: ORM para interação com o banco.
* **Alembic**: Gerenciamento de migrações.
* **Pydantic**: Validação de dados e esquemas.

## 🛠️ Estrutura do Projeto

* `main.py`: Ponto de entrada da aplicação.
* `router.py`: Definição das rotas (endpoints) do CRUD.
* `models.py`: Modelos do banco de dados (SQLAlchemy).
* `schemas.py`: Modelos de validação e resposta (Pydantic).
* `database.py`: Configuração da conexão e sessão do banco.
* `alembic/`: Pasta contendo o histórico de migrações.

---

## ⚙️ Como Configurar e Rodar

### 1. Clonar o repositório
```bash
git clone <url-do-seu-repositorio>
cd backend_pg
```

### 2. Configurar o ambiente virtual (VENV)
```bash
python -m venv .venv
# No Windows:
.venv\Scripts\activate
# No Linux/Mac:
source .venv/bin/activate
```

### 3. Instalar dependências
```bash
pip install fastapi uvicorn sqlalchemy psycopg2-binary alembic python-dotenv
```

### 4. Subir o Banco de Dados (Docker)
Certifique-se de que o Docker Desktop está rodando e execute:
```bash
docker-compose up -d
```
> O banco estará disponível em `localhost:5433` conforme definido no `docker-compose.yml`.

### 5. Executar as Migrações (Alembic)
Para criar as tabelas automaticamente no banco de dados:
```bash
alembic upgrade head
```

### 6. Iniciar a API
```bash
python main.py
```
A API estará rodando em: `http://localhost:5000`

---

## 📖 Documentação da API

O FastAPI gera automaticamente a documentação interativa da API. Com o servidor rodando, acesse:

* **Swagger UI**: [http://localhost:5000/docs](http://localhost:5000/docs)
* **Redoc**: [http://localhost:5000/redoc](http://localhost:5000/redoc)

---

## 🔄 Comandos Úteis do dia a dia

### Adicionando novos campos ao Banco de Dados
Se você alterar o arquivo `models.py`, siga estes passos:
1.  Gere a versão: `alembic revision --autogenerate -m "descricao da mudanca"`
2.  Aplique a versão: `alembic upgrade head`

### Gerenciar o Docker
* **Parar o banco**: `docker-compose stop`
* **Limpar tudo (incluindo dados)**: `docker-compose down -v`

---

## 🔗 Endpoints Principais

| Método | Endpoint | Descrição |
| :--- | :--- | :--- |
| **POST** | `/tarefas/` | Cria uma nova tarefa |
| **GET** | `/tarefas/` | Lista todas as tarefas |
| **GET** | `/tarefas/{id}` | Busca uma tarefa específica |
| **PUT** | `/tarefas/{id}` | Atualiza uma tarefa |
| **DELETE** | `/tarefas/{id}` | Remove uma tarefa |
