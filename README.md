# CalcFlow API 🧮

CalcFlow is a lightweight REST API designed to perform basic mathematical calculations, including addition, subtraction, multiplication, and division.

This is my second backend engineering project, built as part of my journey towards becoming a Backend, DevOps, and Cloud Engineer.

The goal is to strengthen my understanding of Python, REST APIs, query parameters, input validation, and error handling while building a simple and functional backend application.

## 📌 Project Status

✅ Version 1.0.0 completed.

All core mathematical operations, input validation,
division-by-zero error handling, interactive API
documentation and health checks have been implemented
and manually tested.

## 🛠️ Technologies

- Python — Backend programming language
- FastAPI — REST API development
- Uvicorn — Application server
- Swagger UI — Interactive API documentation
- Git — Version control
- GitHub — Source code management
- GitHub Codespaces — Cloud development environment

## ✨ Features

Planned features include:

- Addition
- Subtraction
- Multiplication
- Division
- Decimal number support
- Input validation
- Division-by-zero error handling
- Interactive API documentation
- Application health checks

## 🔗 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /add | Add two numbers |
| GET | /subtract | Subtract two numbers |
| GET | /multiply | Multiply two numbers |
| GET | /divide | Divide two numbers |
| GET | /health | Check application health |

## 📖 Example API Request

Planned request format:

`GET /add?a=10&b=5`

Expected JSON response:

```json
{
    "operation": "add",
    "a": 10,
    "b": 5,
    "result": 15
}
```

## 🧠 The Process

I started this project to reinforce the backend engineering concepts I learned while building my first project, TaskFlow API.

Unlike TaskFlow, CalcFlow does not require a database. This allows me to focus on Python functions, mathematical operations, HTTP requests, and API development without introducing unnecessary complexity.

My approach is to build each feature individually, understand how it works, test it, and document my progress.

## ⚙️ How I'm Building It

- [ ] Create the GitHub repository.
- [ ] Set up GitHub Codespaces.
- [ ] Create a Python virtual environment.
- [ ] Install project dependencies.
- [ ] Configure FastAPI.
- [ ] Create the welcome endpoint.
- [ ] Implement addition.
- [ ] Implement subtraction.
- [ ] Implement multiplication.
- [ ] Implement division.
- [ ] Implement input validation and error handling.
- [ ] Create the health check endpoint.
- [ ] Test all API endpoints.
- [ ] Complete project documentation.

## 📚 What I'm Learning

Through this project, I aim to develop a practical understanding of:

- Python functions
- Arithmetic operators
- Variables and data types
- REST API fundamentals
- HTTP methods and status codes
- Query parameters
- JSON responses
- Input validation
- Error handling and debugging
- API testing
- Git and GitHub workflows

## 🔮 Future Improvements

- Percentage calculations
- Square root calculations
- Exponentiation
- Modulo operations
- Calculation history
- Automated testing
- Docker containerization
- CI/CD automation
- Cloud deployment
- Frontend calculator interface

## ⚙️ Development Progress

- [x] Create GitHub repository
- [x] Set up GitHub Codespaces
- [x] Create virtual environment
- [x] Install dependencies
- [x] Configure FastAPI
- [x] Implement welcome endpoint
- [x] Implement addition
- [x] Implement subtraction
- [x] Implement multiplication
- [x] Implement division
- [x] Implement error handling
- [x] Implement health check
- [x] Test all API endpoints
- [x] Complete documentation

## 📸 Screenshots

### API Documentation

![Swagger UI](screenshots/swagger-ui.png)

### Successful Calculation

![Successful Calculation](screenshots/successful-calculation.png)


## 🚀 How to Run the Project

The following instructions are intended for the first working release.

### 1. Clone the repository

```bash
git clone https://github.com/emmanuelojays/calcflow-api.git
```

### 2. Navigate into the project directory

### 3. Create a virtual environment

### 4. Activate the virtual environment

### 5. Install dependencies

### 6. Start the development server

### 7. Access the application

Local development:

- API: http://localhost:8000
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

When using GitHub Codespaces, open the forwarded port 8000 URL.

## 🎥 Live Demo

A demonstration will be added once the first working version is complete.

## 👨‍💻 Author

Developed by [Emmanuel](https://github.com/emmanuelojays).

*Learning by building, growing through challenges, and improving one commit at a time.*
