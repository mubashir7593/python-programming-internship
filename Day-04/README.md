
# Day 4 - Library System with Classes

## Overview

A Python-based Library Management System demonstrating Object-Oriented Programming (OOP). It manages books, members, borrowing, returns, book searches, and overdue loans.

## Features

- Add books with title, author, ISBN, and copy information.
- Register library members.
- Borrow and return books.
- Enforce a maximum borrowing limit of 3 books per member.
- Prevent borrowing when no copies are available.
- Search books by title, author, or ISBN.
- Calculate due dates 14 days after borrowing.
- Generate overdue reports.
- Handle unknown member IDs and ISBNs with clear messages.

## Class Responsibilities

### Book
Stores book details and manages available copies. It provides `is_available()`, `borrow_copy()`, `return_copy()`, and a readable `__str__()` method.

### Member
Stores member details and borrowed-book records. It enforces the borrowing limit of three books and manages the member's borrowing and return operations.

### Library
Manages the collection of books and registered members. It coordinates borrowing and returning, searches books, and generates overdue reports.

## Why Three Classes?

The responsibilities are separated to make the program easier to understand, maintain, and extend.

- `Book` handles book-related information and copy availability.
- `Member` protects member-specific borrowing rules.
- `Library` coordinates the overall library operations.

Putting everything into one class would mix unrelated responsibilities and make the program harder to maintain and test.

## Due Date Logic

The program uses Python's `datetime.date` and `timedelta`.

Each borrowed book receives a due date 14 days after its borrowing date. The overdue report compares actual date objects rather than strings.

The demo uses a borrowing date 20 days in the past to simulate an overdue loan.

## How to Run

```powershell
python library_system.py
```

## Sample Data

The demonstration uses five fictional books and three fictional members.

All sample data is invented for this project.
