# User Activity Tracker API

## Description
This is a REST API to track user activities. Users can add activities (like login, logout, etc.) and view all recorded activities. Data is stored in a SQLite database for persistence, making it suitable for real-world applications.

## Features
- Add user activity (`POST /add_activity/`)
- View all activities (`GET /activities/`)
- Persistent storage using SQLite
- Built with FastAPI and SQLAlchemy
- PowerShell / curl compatible for testing

## Tech Stack
- Python 3.x
- FastAPI
- SQLAlchemy (ORM)
- SQLite

## Installation

1. Clone the repository:
```bash
git clone https://github.com/<your-username>/UserActivityTracker.git
