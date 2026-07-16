AI Service Assignment

Overview

This project is an AI-powered service developed using FastAPI, Google Gemini, and PostgreSQL. The application answers employee-related queries by retrieving data from a PostgreSQL database through the Repository Pattern. Docker Compose is used to run both the application and the database together.

Features

- FastAPI REST API
- Google Gemini AI Integration
- PostgreSQL Database
- SQLAlchemy ORM
- Docker and Docker Compose
- Repository Pattern Architecture
- Environment Variables using `.env`
- Database Initialization using `init.sql`
- Persistent Database Storage using Docker Volumes
- Flow Guard for Blocking Unsafe Requests
- Structured JSON Responses



Project Structure

text
AI-Service-Assignment/

├── ai_service.py
├── config.py
├── database.py
├── gateway.py
├── guardrails.py
├── init.sql
├── main.py
├── models.py
├── repository.py
├── schemas.py
├── tools.py
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md


Architecture

text
Client
   │
   ▼
FastAPI Routes
   │
   ▼
AI Service
   │
   ▼
Tool Factory
   │
   ▼
Employee Repository
   │
   ▼
PostgreSQL Database

The application follows the Repository Pattern. The in-memory repository was replaced with a PostgreSQL repository while keeping the service layer and API routes unchanged. This demonstrates proper separation of concerns and a clean architecture.



Technologies Used

- Python
- FastAPI
- PostgreSQL
- SQLAlchemy
- Docker
- Docker Compose
- Google Gemini API



Getting Started

Clone the repository:

bash
git clone https://github.com/YOUR_USERNAME/AI-Service-Assignment.git
cd AI-Service-Assignment


Replace `YOUR_USERNAME` with your actual GitHub username after uploading the repository.



Environment Variables

Create a `.env` file using the `.env.example` file.

Example:

env
DATABASE_URL=postgresql://postgres:password@db:5432/employee_db

POSTGRES_USER=postgres
POSTGRES_PASSWORD=password
POSTGRES_DB=employee_db

API_KEY=YOUR_GEMINI_API_KEY




Run the Application

Build and start the complete application:

bash
docker compose up --build


Application URL:


http://localhost:8000


Swagger API Documentation:


http://localhost:8000/docs


Stop the application:

bash
docker compose down




Database

The PostgreSQL database is automatically initialized using the `init.sql` file during the first startup.

SQLAlchemy is used to communicate with the database through the repository layer.



API Example

Endpoint


GET /ask/{question}


Example Request


what is ali salary


Example Response

json
{
    "answer": "Ali's salary is 50000",
    "tool_used": "get_salary",
    "success": true
}




Flow Guard

The application blocks unsafe requests containing restricted keywords.

Blocked Keywords

- drop
- delete
- hack
- shutdown

Example


delete database


Response

json
{
    "answer": "Blocked word detected: delete",
    "tool_used": "flow_gate",
    "success": false
}




Repository Pattern

The original in-memory repository was replaced with a PostgreSQL repository implementing the same interface.

The service layer and API routes were not modified, demonstrating a clean architecture where only the data access layer changed.



Docker Support

The project uses Docker Compose to run the complete stack.

Start containers:

bash
docker compose up


Stop containers:

bash
docker compose down


The application container and PostgreSQL database container start together using a single command.



Persistence Verification

Database persistence was verified using Docker Volumes.

Verification steps:

1. Started the application using `docker compose up`.
2. Retrieved employee data through the API.
3. Stopped all containers using `docker compose down`.
4. Restarted the application using `docker compose up`.
5. Retrieved the same employee data again.

The employee information remained available after restarting both the application and the PostgreSQL container.

PostgreSQL also displayed the following message:


PostgreSQL Database directory appears to contain a database; Skipping initialization


This confirms that the Docker Volume successfully preserved the database across container restarts.



Notes

- PostgreSQL runs inside a Docker container.
- Database files are stored in a Docker Volume for persistence.
- Environment variables are managed using `.env`.
- A sample configuration is provided in `.env.example`.
- SQLAlchemy is used for all database operations.

