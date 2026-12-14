# PROJECT REPORT
## LIBRARY MANAGEMENT SYSTEM USING PYTHON

### 1. Abstract
The Library Management System is a desktop application developed using Python. It helps maintain book records and track book issue and return transactions. Tkinter is used to create the graphical user interface, while SQLite stores the information locally. The application supports adding, viewing, searching, updating and deleting books, issuing books to borrowers and recording returns. Available-copy counts are updated after issue and return operations.

### 2. Introduction
Libraries need to organize book information and borrowing activities. Manual records can make it difficult to search for books and track available copies. This project provides a simple desktop application for managing basic book details and issue/return transactions.

### 3. Problem Statement
Manual library record management can be time-consuming and may make it difficult to track available copies and borrowing history. This project provides a basic digital solution for book records and issue/return tracking.

### 4. Objectives
1. Develop a desktop application using Python.
2. Create a GUI using Tkinter.
3. Store book and transaction data using SQLite.
4. Implement add, view, search, update and delete operations.
5. Record book issue and return transactions.
6. Update available-copy counts automatically.
7. Validate basic user input.

### 5. Technologies Used
- Python: application logic.
- Tkinter: graphical user interface.
- SQLite: local database.
- sqlite3: Python database connectivity module.
- VS Code: code editor.

### 6. Requirements
Software: Windows/macOS/Linux, Python 3, VS Code (recommended).
Hardware: laptop or desktop computer, keyboard, mouse and display.

### 7. Modules
1. Book Management: add, view, search, update and delete book records.
2. Issue Book: save book ID, borrower name, roll number and issue date.
3. Return Book: mark an issue as returned and restore one available copy.
4. Search: find books and issue records.
5. Database: preserve records between application sessions.

### 8. Database Design
The application uses two tables.

**books**
| Field | Type | Description |
|---|---|---|
| id | INTEGER | Primary key, auto-generated |
| title | TEXT | Book title |
| author | TEXT | Author |
| category | TEXT | Category |
| total | INTEGER | Total copies |
| available | INTEGER | Available copies |

**issues**
| Field | Type | Description |
|---|---|---|
| id | INTEGER | Primary key |
| book_id | INTEGER | Related book ID |
| borrower | TEXT | Borrower name |
| roll | TEXT | Borrower roll number |
| issue_date | TEXT | Issue date |
| return_date | TEXT | Return date |
| status | TEXT | Issued or Returned |

### 9. Working Methodology
1. Application starts and creates database tables if required.
2. User enters book details in the Book Management tab.
3. Python validates the data and stores it in SQLite.
4. Book records are displayed in a table.
5. User enters book ID and borrower details to issue a book.
6. System checks that the book exists and a copy is available.
7. An issue record is saved and available quantity decreases.
8. When returned, the issue status and return date are updated and available quantity increases.
9. Search fields help locate records.

### 10. CRUD and Database Operations
- Create: INSERT adds a book or issue record.
- Read: SELECT retrieves records.
- Update: UPDATE modifies book details or return status.
- Delete: DELETE removes a book when it has no active issue.

### 11. Testing
| Test | Expected result |
|---|---|
| Add valid book | Book appears in table |
| Empty required field | Warning appears |
| Negative/non-numeric quantity | Input rejected |
| Search title/author | Matching books shown |
| Issue available book | Issue saved; available count decreases |
| Issue unavailable book | Warning appears |
| Return issued book | Status becomes Returned; available count increases |
| Restart application | Saved records remain |

### 12. Advantages
- Easy graphical interface.
- Persistent local data storage.
- Faster book searching.
- Tracks available copies.
- Maintains basic issue/return history.

### 13. Limitations
- Intended for local single-computer use.
- No login or user roles.
- No fine calculation or due-date reminders.
- Dates are entered manually in YYYY-MM-DD format.
- This is a beginner demonstration project, not a production system.

### 14. Future Scope
- Add librarian login and roles.
- Add due dates, fines and reminders.
- Add member registration.
- Export reports to CSV or Excel.
- Add barcode scanning.
- Support multiple computers using a server database.

### 15. Conclusion
The project demonstrates how Python, Tkinter and SQLite can be combined to create a desktop library application. It manages book details and tracks issue/return transactions while updating available copies. It provides practical experience in GUI design, database connectivity, SQL operations, validation and testing.

### 16. References
1. Python Documentation: https://docs.python.org/3/
2. Tkinter Documentation: https://docs.python.org/3/library/tkinter.html
3. sqlite3 Documentation: https://docs.python.org/3/library/sqlite3.html
4. SQLite Documentation: https://www.sqlite.org/docs.html
