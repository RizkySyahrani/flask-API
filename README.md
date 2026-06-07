# Python API

This is a simple Flask API project using SQLite and SQLAlchemy.

## Introduction

This project provides a basic user management API with endpoints to create, read, update, and delete users. It is built for local development and can be run on port `5000`.

## Tech Stack

- Python
- Flask
- Flask-SQLAlchemy
- SQLite

## How to Run Locally

1. Activate your Python virtual environment.
   - Windows PowerShell:
     powershell
     .\api_env\Scripts\Activate.ps1
   - Windows Command Prompt:
     cmd
     .\api_env\Scripts\activate.bat
2. Install dependencies if needed:
   powershell
   pip install -r requirements.txt
3. Start the app:
   powershell
   python main.py

The app will run on:

http://localhost:5000

## How to Test the API

Use a browser or API tool like Postman, Insomnia, curl, Thunder Client, or HTTPie.

### Example endpoints

- `GET /` — welcome message
- `GET /users` — list all users
- `POST /users` — create a new user
- `GET /users/<id>` — get a specific user
- `PUT /users/<id>` — update a user
- `DELETE /users/<id>` — delete a user

### Example curl request

bash
curl -X POST http://localhost:5000/users \
 -H "Content-Type: application/json" \
 -d '{"username":"josh","email":"josh@example.com","password_hash":"secret"}'

## Notes

- The project uses port `5000` by default.
- For production, use a dedicated WSGI server instead of Flask's built-in server.
- This project are created for learning and upskilling purposes, so it might be not good enought or lack of tech stack. Therefore i always open and welcome about critics, others perspective or anythings for better and long term interest.
