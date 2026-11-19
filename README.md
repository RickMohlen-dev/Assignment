
# Task Manager

A simple command-line Task Manager built with Python.

This project was created as a learning assignment to practice Python programming, JSON file handling, functions and Docker.

## Features

- Add new tasks
- List all tasks
- Mark tasks as completed
- Delete tasks
- Automatically save tasks to a JSON file
- Automatically load tasks when the application starts
- Unique task IDs using UUID
- Input validation and error handling

## Requirements

- Python 3.9 or higher (tested using Python 3.12 in Docker)
- Docker (optional)

The Docker image uses Python 3.12-slim.

## Project Structure

- `main.py` - Main application
- `Dockerfile` - Docker configuration
- `.gitignore` - Files excluded from Git
- `tasks.json` - Automatically generated locally when tasks are saved (not included in Git)

## Running with Python

1. Open a terminal in the project folder.
2. Run the application:

```bash
python main.py
```

## Running with Docker

1. Make sure Docker Desktop is running.
2. Open a terminal in the project folder.
3. Build the Docker image:

```bash
docker build -t task-manager .
```

4. Start the application:

```powershell
docker run -it --name task-manager-app -v "${PWD}:/app" task-manager
```

## Design Choices

- **Functions:** The application uses separate functions to keep the code organized and reusable.
- **UUID:** Every task receives a unique ID.
- **JSON:** Tasks are stored in a JSON file so they remain available after restarting the application.
- **Docker:** Docker makes it possible to run the application in an isolated container.
- **Python 3.12:** The Docker image uses Python 3.12-slim to keep the image lightweight.
- **Standard library:** Only built-in Python modules are used. No external packages are required.
