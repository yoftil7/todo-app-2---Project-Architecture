## CLI To-Do App

A simple command-line To-Do application built with Python.
This project demonstrates clean project architecture, JSON-based storage, and unit testing with pytest.

# Features

Add tasks

Mark tasks as completed

Delete tasks

List all tasks (with pending/completed status)

Persists tasks in a local JSON file

## Project Structure

todo_app2/
│── cli/
│ └── app.py # CLI entry point
│── models/
│ └── task.py # Task model
│── services/
│ └── task_service.py # Business logic
│── storage/
│ └── storage.py # JSON storage handler
│── tests/
│ └── test_tasks.py # Unit tests with pytest
│── tasks.json # Data file (auto-created)
│── pytest.ini # pytest config
│── README.md

# Installation

Clone the repository:
git clone https://github.com/your-username/todo_app2.git
cd todo_app2

# Usage

Run commands with:

python3 -m cli.app [command] [args...]

Available Commands

Add a task

python3 -m cli.app add "Buy groceries"

List tasks

python3 -m cli.app list

Complete a task

python3 -m cli.app complete 1

Delete a task

python3 -m cli.app delete 1

# Running Tests

install pytest: pip3 install pytest
run test: pytest -v

# Example

$ python3 -m cli.app add "Finish Python project"
Task added: [Pending] 1: Finish Python project

$ python3 -m cli.app list
[Pending] 1: Finish Python project

$ python3 -m cli.app complete 1
Task ID - 1, is marked completed

$ python3 -m cli.app list
[Completed] 1: Finish Python project

# Learning Goals

This project was built as part of a Python learning curriculum to practice:

Object-Oriented Programming (OOP)

Separation of concerns (Models, Services, Storage, CLI)

JSON persistence

Unit testing with pytest
