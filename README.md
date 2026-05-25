# 🏦 Bank API

API RESTful assíncrona desenvolvida com FastAPI para gerenciamento de operações bancárias como depósitos, saques e extrato bancário, utilizando autenticação JWT e banco de dados PostgreSQL.

---

# ✨ Funcionalidades

✅ Cadastro de usuários
✅ Login com JWT
✅ Conta bancária automática
✅ Depósitos
✅ Saques
✅ Validação de saldo
✅ Extrato bancário
✅ Operações assíncronas
✅ Documentação automática com Swagger/OpenAPI

---

# 🚀 Tecnologias Utilizadas

<div align="left">

| Tecnologia      | Descrição                   |
| --------------- | --------------------------- |
| Python          | Linguagem principal         |
| FastAPI         | Framework da API            |
| PostgreSQL      | Banco de dados              |
| SQLAlchemy      | ORM                         |
| AsyncIO         | Operações assíncronas       |
| JWT             | Autenticação                |
| Poetry          | Gerenciador de dependências |
| Swagger/OpenAPI | Documentação da API         |

</div>

---

# 📂 Estrutura do Projeto

```bash
bank_api/
│
├── app/
│   ├── core/
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── deps.py
│   │   └── security.py
│   │
│   ├── models/
│   │   ├── account.py
│   │   ├── transaction.py
│   │   └── user.py
│   │
│   ├── routers/
│   │   ├── auth.py
│   │   └── transactions.py
│   │
│   ├── schemas/
│   │   ├── account.py
│   │   ├── transaction.py
│   │   └── user.py
│   │
│   ├── create_tables.py
│   ├── test_db.py
│   └── main.py
│
├── pyproject.toml
├── poetry.lock
└── .env
```

---

# ⚙️ Configuração do Ambiente

## 1️⃣ Clone o repositório

```bash
git clone https://github.com/LucasHenrique-d/bank_api
```

```bash
cd bank_api
```

---

## 2️⃣ Configure o Poetry

```bash
poetry config virtualenvs.in-project true
```

---

## 3️⃣ Instale as dependências

```bash
poetry install
```

---

# 🗄️ Configuração do Banco de Dados

Crie um banco PostgreSQL chamado:

```sql
bank_db
```

---

## Configure o arquivo `.env`

```env
DATABASE_URL=postgresql+asyncpg://postgres:[YOUR_PASSWORD]@localhost/bank_db

SECRET_KEY=[YOUR_SECRET_KEY]

ALGORITHM=HS256

ACCESS_TOKEN_EXPIRE_MINUTES=60
```

---

# 🚀 Executando o Projeto

## Criar tabelas

```bash
poetry run python app/create_tables.py
```

---

## Executar a API

```bash
poetry run uvicorn app.main:app --reload
```

---

# 📚 Documentação Swagger

Acesse:

```bash
http://127.0.0.1:8000/docs
```

---

# 🔐 Autenticação JWT

A API utiliza JWT Bearer Token para proteger endpoints privados.

Fluxo:

1. Registrar usuário
2. Fazer login
3. Copiar token JWT
4. Autorizar no Swagger

---

# 📌 Endpoints

## 🔑 Auth

### Registrar usuário

```http
POST /auth/register
```

### Login

```http
POST /auth/login
```

---

## 💰 Transações

### Depositar

```http
POST /transactions/deposit
```

### Sacar

```http
POST /transactions/withdraw
```

### Extrato bancário

```http
GET /transactions/statement
```

---

# 🧪 Exemplo de Fluxo

## Cadastro

```json
{
  "username": "lucas",
  "password": "123456"
}
```

---

## Depósito

```json
{
  "amount": 1000
}
```

---

## Saque

```json
{
  "amount": 300
}
```

---

## Extrato

```json
{
  "id": 1,
  "balance": 700,
  "transactions": [
    {
      "id": 1,
      "type": "deposit",
      "amount": 1000
    },
    {
      "id": 2,
      "type": "withdraw",
      "amount": 300
    }
  ]
}
```

---

# 🛡️ Regras de Negócio

✅ Não permite depósitos negativos
✅ Não permite saques negativos
✅ Não permite saque sem saldo
✅ Apenas usuários autenticados acessam operações financeiras

---

# 🌌 Melhorias Futuras

* [ ] Docker
* [ ] Alembic Migrations
* [ ] Testes automatizados
* [ ] Transferência entre contas
* [ ] Paginação de extrato
* [ ] Refresh Token
* [ ] Rate Limiting
* [ ] CI/CD
* [ ] Deploy em nuvem

---

# 👨‍💻 Autor

Desenvolvido por Lucas Henrique 🚀
