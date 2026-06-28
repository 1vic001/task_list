# Todo/Task Manager

A command-line task management application built with Python.

## Features
- Add tasks with a name and deadline date
- Mark tasks as complete
- View tasks sorted by deadline, separated into due and completed
- Overdue tasks highlighted automatically
- Data persists between sessions using JSON file storage

## Concepts used
- Object Oriented Programming (2 classes: TaskList, Task)
- File I/O with JSON serialization
- datetime for deadline tracking and overdue detection
- Sorting with lambda functions
- List comprehensions and generator expressions

## How to run
python todo_manager.py

## Menu options
| Option | Description |
|--------|-------------|
| 1 | Add a new task |
| 2 | Mark a task as complete |
| 3 | View all tasks |
| 4 | Save and quit |

## Date format
All dates should be entered in DD-MM-YYYY format

## Example output
```
Due:
1. Buy groceries, 30-06-2026
2. Clean room, 05-07-2026

Done:
1. Call dentist, 20-06-2026 ✔️
```
