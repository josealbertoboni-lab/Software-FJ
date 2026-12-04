
# SOFTWARE FJ
### Integrated Management System

![Python](https://img.shields.io/badge/Python-3.14-blue)
![GUI](https://img.shields.io/badge/GUI-Tkinter-green)
![Tests](https://img.shields.io/badge/Tests-29%20Passed-brightgreen)
![Version](https://img.shields.io/badge/Version-1.0.0-blue)

## Project Overview

Software FJ is an integrated management system developed
in Python using Object-Oriented Programming (OOP).

The application provides a graphical environment for
managing customers, services, reservations, financial
statistics, and system event logs.

## Academic Information

- University: Universidad Nacional Abierta y a Distancia (UNAD)
- School: ECBTI
- Course: Programming
- Course Code: 213023
- Group: 28
- Year: 2026

## Main Features

- Customer registration and validation.
- Specialized service management.
- Room booking.
- Equipment rental.
- Technology consulting.
- Reservation creation, confirmation, and cancellation.
- Tax and discount calculations.
- Revenue and management statistics.
- Controlled exception handling.
- System event logging.
- Graphical management dashboard.
- Automated testing.

## Technologies

- Python 3.14
- Tkinter
- Object-Oriented Programming
- Python Logging
- Git
- GitHub
- Visual Studio Code

## Object-Oriented Programming

The project applies the following programming principles:

- Encapsulation
- Inheritance
- Polymorphism
- Abstraction
- Modular programming
- Exception handling

## Project Structure

```text
Software-FJ/
├── main.py
├── interfaz.py
├── sistema.py
├── entidades.py
├── servicios.py
├── reservas.py
├── excepciones.py
├── pruebas.py
├── logs/
│   └── sistema.log
├── README.md
└── .gitignore
```

## Module Description

| Module | Responsibility |
|--------|----------------|
| main.py | Application entry point |
| interfaz.py | Graphical user interface |
| sistema.py | Business logic and system management |
| entidades.py | Customer and base entities |
| servicios.py | Specialized service classes |
| reservas.py | Reservation management |
| excepciones.py | Custom exceptions |
| pruebas.py | Automated functional tests |
| logs/ | Runtime event records |

## Installation

Clone the repository:

```bash
git clone https://github.com/josealbertoboni-lab/Software-FJ.git
```

Access the project directory:

```bash
cd Software-FJ
```

Ensure that Python and Tkinter are available.

## Running the Application

```bash
python main.py
```

## Running Automated Tests

```bash
python pruebas.py
```

## Test Results

| Indicator | Result |
|-----------|--------|
| Total tests | 29 |
| Passed tests | 29 |
| Failed tests | 0 |
| Reported success rate | 100% |
| Graphical verifications | 11/11 |

## Data Management

Software FJ uses in-memory data structures.

An external database is not required. Operational data
is reset when the application is restarted.

System events are recorded in the runtime log file.

## Exception Handling

The system provides controlled error handling for
invalid input, duplicate customers, nonexistent customers,
and other invalid operations.

## Project Status

Version 1.0.0 - Academic prototype.

The implemented functionality has been tested through
automated tests and manual graphical verification.

## Author

Jose Alberto Bonilla Arzuaga

Systems Engineering Student

Universidad Nacional Abierta y a Distancia - UNAD

## Academic Purpose

This project was developed for educational purposes
as part of the Programming course at UNAD.

---

**SOFTWARE FJ | Integrated Management System | 2026**
