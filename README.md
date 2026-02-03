# 🧩 CrudAPI – API de Tarefas (FastAPI)

API REST simples para gerenciamento de tarefas (**CRUD**) desenvolvida com **FastAPI**, **SQLAlchemy**, **Alembic** e **PostgreSQL**. Projeto com foco em aprendizado de backend, boas práticas e organização de código.

---

## 🚀 Tecnologias utilizadas

* **Python 3.11+**
* **FastAPI** – framework web
* **SQLAlchemy 2.0** – ORM
* **Alembic** – versionamento de banco de dados (migrations)
* **PostgreSQL** – banco de dados relacional
* **Docker / Docker Compose** – ambiente de banco (opcional)
* **Poetry** – gerenciamento de dependências

---

## 📁 Estrutura do projeto

```
crud_api/
├── alembic/
│   ├── versions/          # Migrations
│   ├── env.py
│   └── script.py.mako
│
├── crud_api/
│   └── app/
│       ├── routers/
│       │   └── tarefas.py # Rotas da API
│       ├── db.py          # Configuração do banco
│       ├── models.py      # Models SQLAlchemy
│       ├── schemas.py     # Schemas Pydantic
│       └── main.py        # Aplicação FastAPI
│
├── alembic.ini
├── docker-compose.yml
├── pyproject.toml
├── Makefile
└── README.md
```

---

## 🧠 Modelo de dados – Tarefa

Campos da tabela `tarefas`:

| Campo      | Tipo      | Descrição               |
| ---------- | --------- | ----------------------- |
| id         | integer   | Identificador único     |
| titulo     | varchar   | Título da tarefa        |
| descricao  | varchar   | Descrição da tarefa     |
| concluida  | boolean   | Status da tarefa        |
| prioridade | integer   | Prioridade (default: 1) |
| created_at | timestamp | Data de criação         |

---

## 📌 Endpoints disponíveis

### ➕ Criar tarefa

`POST /`

```json
{
  "titulo": "Comprar frango",
  "descricao": "Ir ao mercado",
  "prioridade": 1
}
```

---

### 📄 Listar todas as tarefas

`GET /`

---

### 🔍 Buscar tarefa por ID

`GET /{id}`

---

### ✏️ Atualizar tarefa

`PATCH /{id}`

```json
{
  "titulo": "Novo título",
  "concluida": true
}
```

---

### 🗑️ Deletar tarefa

`DELETE /{id}`

---

## ▶️ Como rodar o projeto

### 1️⃣ Clonar o repositório

```bash
git clone <repo-url>
cd crud_api
```

### 2️⃣ Ativar ambiente virtual (Poetry)

```bash
poetry install
poetry shell
```

### 3️⃣ Subir o banco de dados

```bash
docker-compose up -d
```

### 4️⃣ Rodar as migrations

```bash
alembic upgrade head
```

### 5️⃣ Iniciar a aplicação

```bash
make run
# ou
uvicorn crud_api.app.main:app --reload
```

---

## 📚 Documentação automática (Swagger)

Após iniciar o projeto, acesse:

👉 **[http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)**

---

## 🎯 Objetivo do projeto

* Praticar desenvolvimento backend
* Aplicar CRUD completo com FastAPI
* Utilizar migrations com Alembic
* Integrar API + banco de dados
* Servir como projeto de portfólio


---

🔥 Projeto simples, mas com stack **profissional**.
