# Project Name: [Insert Project Title Here]
### CS 125: Programming for Everyone II
**Student Name:** [Your Name]  
**Student ID:** [Your Student ID]  
**Date:** [Date]

---

## Project Overview
[Provide a brief 2-3 sentence description of the application. For example: "A Python-based Library Management System that demonstrates Object-Oriented Programming (OOP) principles like inheritance and encapsulation, integrated with a SQLite database for persistent storage."]



## Technical Architecture
This project is structured using a **Modular Architecture** to ensure separation of concerns:

* **`database.py`**: Contains the `Database` utility class and context manager for SQLite connections.
* **`models.py`**: Defines the data structures (e.g., `Book`, `Author`) and handles CRUD (Create, Read, Update, Delete) logic.
* **`main.py`**: The entry point of the application containing the menu-driven command-line interface.



## Key Features
- **Persistent Storage**: Utilizes SQLite to save data across sessions.
- **Data Validation**: Includes logic to verify ISBN formats and publication years before saving.
- **Relational Mapping**: Implements Foreign Key relationships between Authors and Books.
- **Error Handling**: Uses `try-except` blocks and database rollbacks to prevent data corruption.

## Installation & Usage

### Prerequisites
- Python 3.8 or higher
- SQLite3 (built-in with Python)

### Setup
1. Clone the repository:
   ```bash
   git clone [https://github.com/](https://github.com/)[your-username]/[your-repo-name].git
2. Project Entry Point
3. ```bash
   main.py