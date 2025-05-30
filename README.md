# FinTrack

FinTrack é uma API para controle de transações financeiras. A aplicação foi desenvolvida com Flask e oferece uma API RESTful para gerenciamento de contas e transações, com suporte a filtros, validações de negócios e testes automatizados.

Este projeto faz parte de um desafio técnico e tem como objetivos:

- Praticar arquitetura limpa com Flask
- Trabalhar boas práticas de REST API
- Explorar testes unitários e de integração
- Usar Docker para isolar e padronizar o ambiente de execução

---

## Informações rápidas

### Inicialização
Para iniciar a aplicação com Docker, execute:

```bash
docker compose up --build
```
A aplicação ficará disponivel em http://localhost:5000/

### Endpoints de exemplo:
GET http://localhost:5000/api/accounts/
GET http://localhost:5000/api/accounts/1/dashboard
GET http://localhost:5000/api/accounts/1/transactions?page=1&page_size=3&type=expenses&start_date=2024-05-01&end_date=2024-05-31
GET http://localhost:5000/api/transactions/

---

## O que mais eu faria


---

## Funcionalidades

- Listagem de contas e transações
- Criação de transações com regras de negócio
- Filtros por tipo de transação e intervalo de datas
- Cálculo automático do saldo por conta
- Documentação e testes automatizados
- Validações desacopladas da camada de rota

---

## Tecnologias Utilizadas

- Python 3.11
- Flask
- Postgresql
- SQLite (em desenvolvimento e testes)
- Docker & Docker Compose
- Pytest

---

## Estrutura do Projeto

```
app/
├── models/               # Models do SQLAlchemy
├── routes/               # Rotas da aplicação
├── services/             # Lógica de negócio (camada de serviços)
├── validators/           # Validações específicas de negócio
├── __init__.py           # Inicialização da aplicação Flask
tests/
├── test_*.py             # Testes automatizados com Pytest
conftest.py               # Fixtures globais de testes
Dockerfile
docker-compose.yml
README.md
```

---

## Como usar o projeto

### Subir a aplicação

Para iniciar a aplicação com Docker, execute:

```bash
docker compose up --build
```

---

### Resetar a aplicação

Para resetar os dados e remover os volumes (inclusive o banco de dados), execute:

```bash
docker compose down -v
```

 Todos os dados serão apagados. Use com cautela.

---

### Rodar os testes

Para executar os testes dentro do container:

```bash
docker compose exec app pytest
```

---

### Rodar o lint

O projeto utiliza `pre-commit` com ferramentas como `flake8`, `black` e `isort`.

Para executar o lint manualmente dentro do container:

```bash
docker compose exec app pre-commit run --all-files
```


---

##  Endpoints principais

- `GET /api/accounts`  
  Lista todas as contas

- `GET /api/accounts/<id>/transactions`  
  Lista as transações da conta com suporte a filtros (`type`, `start_date`, `end_date`, `page`, `page_size`)

- `POST /api/transactions`  
  Cria uma nova transação. Valida o tipo, valor e data automaticamente.

- `GET /api/accounts/<id>/dashboard`  
  Retorna os dados da conta e saldo total

---

## Observações

- Transações com `type = "expenses"` devem ter `amount` negativo.
- Transações com `type = "incomes"` ou `"refunds"` devem ter `amount` positivo.
- `amount = 0` não é permitido.
- Se a data não for informada, será usada a data atual.

---

## Autor

Desenvolvido por [Andrey Rocha](https://www.linkedin.com/in/andrey-hurpia-da-rocha-aa75741b/)

---

## Licença

Este projeto é de uso livre e educativo.
