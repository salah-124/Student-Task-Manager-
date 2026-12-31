# Student Task Manager

A Python and Streamlit web application that helps students organise study tasks and track completion progress.

## Features

- Add tasks with subject, priority and due date
- Mark tasks as done and view completion progress
- Clear completed tasks
- Download tasks as a CSV file
- Personalised sidebar greeting
- Feedback form

## Tech Stack

Python · Streamlit · Pandas

## Screenshots

<img src="docs/screenshots/tasks-01.jpg" alt="Add A Task" width="240"> <img src="docs/screenshots/tasks-02.jpg" alt="Task Details" width="240"> <img src="docs/screenshots/tasks-03.jpg" alt="Your Tasks" width="240"> <img src="docs/screenshots/tasks-04.jpg" alt="Feedback" width="240">

## Project Structure

```text
student_task_manager.py  # the whole Streamlit app: page config, sidebar,
                         # add-task form, task list/progress and feedback form
README.md
```

A single-file Streamlit application using Pandas for the task table and CSV download; task data lives in the Streamlit session.

## Getting Started

### Requirements

Python 3.

### Run

```bash
pip install streamlit pandas
streamlit run student_task_manager.py
```

## Project Status

This project is part of Salah Ayman's application-development portfolio.

## Author

**Salah Ayman**  
GitHub: https://github.com/salah-124
