# Task Manager

A simple command-line Task Manager built with Python.

This project was created as a learning assignment to practice Python programming, JSON file handling and Docker.

## Features

- Add new tasks
- List all tasks
- Mark tasks as completed
- Delete tasks
- Save tasks to a JSON file
- Load tasks from a JSON file
- Unique task IDs using UUID

## Requirements

- Python 3.9 or higher
- Docker (optional, for running the application in a container)

## Project Structure

- `main.py` - Main application
- `Dockerfile` - Docker configuration
- `tasks.json` - Task storage (created when saving tasks)
- `README.md` - Project documentation

## Running with Python

1. Make sure Python 3.9 or higher is installed.
2. Open a terminal in the project folder.
3. Run the application:

```bash
python main.py
```

## Running with Docker

1. Make sure Docker Desktop is installed and running.
2. Open a terminal in the project folder.
3. Build the Docker image:

```bash
docker build -t task-manager .
```

4. Start the application:

```bash
docker run -it --name task-manager-app -v "${PWD}:/app" task-manager
```
