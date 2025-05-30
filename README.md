
# FinTrack — Financial Transactions Dashboard

FinTrack is a lightweight and practical dashboard for managing financial transactions. The application was developed with Flask and offers a RESTful API for managing accounts and transactions, with support for filters, business validations, and automated tests.

This project is part of a technical challenge and aims to:

- Practice clean architecture using Flask  
- Apply REST API best practices  
- Explore unit and integration testing  
- Use Docker to isolate and standardize the runtime environment  

---

## Quick start

```bash
docker compose up --build
```
To reset all data:
```bash
docker compose down -v
```

The application will be available at http://localhost:5000
Example Endpoints

    GET http://localhost:5000/api/accounts/

    GET http://localhost:5000/api/accounts/1/dashboard

    GET http://localhost:5000/api/accounts/1/transactions?page=1&page_size=3&type=expenses&start_date=2024-05-01&end_date=2024-05-31

    GET http://localhost:5000/api/transactions/

---

## Self-Critique

Since I'm still learning Flask, some design choices reflect a beginner's understanding of the framework. For instance, in Django, it's common to define a property method like @property def balance(self) within the Account model to dynamically calculate and access the account balance. I'm unsure if Flask-SQLAlchemy supports this idiom directly, but it would be a clean approach worth exploring.

Some configuration values that could be placed in a .env file (e.g., database URI, secret keys) were left hardcoded in the project to simplify setup and avoid additional complexity during development. For a production environment, however, managing sensitive or environment-specific configurations via .env is strongly recommended.

The seed was added as a method, that runs automacally, and it is for evaluating the application. It could be done by some SQL startup file.

## Scalability Considerations

Some components would need improvement to scale effectively:

### Data Caching

For example, the account balance is calculated by summing all transaction records, which may involve reading a large number of rows from the database. Introducing caching strategies (e.g., Redis) could significantly reduce database load and improve performance for frequently accessed endpoints. This
also could be calculated in background and update some field. Another solution is add an extra field
like "balance_after_transacion" for every transaction.

### Pagination & Filtering

Some endpoints support basic pagination, but further optimization and filtering strategies may be required for large datasets. Adding indexed columns and optimized queries would become important with a growing user base.

### Authentication & Authorization

Currently absent, these would be essential for a multi-user setup. Once authentication is implemented, the user would be able to access the /api/dashboard route, which would automatically identify the authenticated account and return their personal dashboard data. Future updates may also include role-based access controls.

### Separation of Concerns

As the app grows, more logic should be moved from route handlers to dedicated service and validation layers. This modularity helps maintain code clarity and testability, especially as features and rules increase in complexity.

### Database Migrations

At this stage, table definitions are recreated on each test run. Incorporating Alembic for migrations would be critical in a real-world deployment to manage schema evolution safely.

--

## Features

- Listing of accounts and transactions  
- Transaction creation with business rules  
- Filters by transaction type and date range  
- Automatic balance calculation per account  
- Documentation and automated testing  
- Validations decoupled from the route layer  

---

## Technologies Used

- Python
- Flask
- SQLAlchemy
- SQLite (for development and testing)
- Docker & Docker Compose
- Pytest
- pre-commit (flake8, black, isort) 

---

## Project Structure

```
app/
├── models/               # SQLAlchemy models
├── routes/               # Application routes
├── services/             # Business logic (service layer)
├── validators/           # Business-specific validations
├── __init__.py           # Flask app initialization
tests/
├── test_*.py             # Automated tests using Pytest
conftest.py               # Global test fixtures
Dockerfile
docker-compose.yml
README.md
```

---

## How to Use the Project

### Start the Application

To start the application using Docker, run:

```bash
docker compose up --build
```

---

### Reset the Application

To reset the data and remove volumes (including the database), run:

```bash
docker compose down -v
```
All data will be deleted. Use with caution.

---

### Run Tests

To run the tests inside the container:

```bash
docker compose exec app pytest
```

---


## Main Endpoints

- `GET /api/accounts`  
  Lists all accounts

- `GET /api/accounts/<id>/transactions`  
  Lists account transactions with support for filters (`type`, `start_date`, `end_date`, `page`, `page_size`)

- `POST /api/transactions`  
  Creates a new transaction. Automatically validates type, amount, and date.

- `GET /api/accounts/<id>/dashboard`  
  Returns account details and total balance

---

## Notes

- Transactions with `type = "expenses"` must have a negative `amount`.  
- Transactions with `type = "incomes"` or `"refunds"` must have a positive `amount`.  
- `amount = 0` is not allowed.  
- If no date is provided, the current date will be used.  

---

##  Author

Developed by [Andrey Rocha](https://www.linkedin.com/in/andrey-hurpia-da-rocha-aa75741b/)

---

## License

This project is for free and educational use.