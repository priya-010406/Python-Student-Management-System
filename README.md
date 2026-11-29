
# Student Management System

## Project Overview
A web-based Student Management System developed using Python Flask and SQLite.

It allows users to manage student records through a simple dashboard.

## Features
- Add student records
- View all students
- Edit student details
- Delete student records
- Input validation
- SQLite database integration
- Application logging
- Flask REST API

## Technologies Used
- Python
- Flask
- SQLite
- HTML
- CSS
- JavaScript

## Project Structure

Student_Management_System/
- app.py
- database.py
- logger_config.py
- requirements.txt
- routes/
- templates/
- static/
- logs/

## Database Schema

Table: students

| Column | Data Type | Description |
|---|---|---|
| id | INTEGER | Primary Key |
| name | TEXT | Student Name |
| email | TEXT | Unique Email |
| course | TEXT | Course Name |
| marks | REAL | Student Marks |

## Installation

1. Clone the repository.
2. Install dependencies:

pip install -r requirements.txt

3. Run the application:

python app.py

4. Open http://127.0.0.1:5000 in your browser.

## API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | /students | View students |
| POST | /students | Add student |
| PUT | /students/<id> | Update student |
| DELETE | /students/<id> | Delete student |

## Logging
Application activities and errors are recorded in the logs folder.

## Future Improvements
- User authentication
- Search and filter students
- Student performance reports
- Responsive dashboard

## Project
Python Capstone Project
