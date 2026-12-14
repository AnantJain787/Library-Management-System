LIBRARY MANAGEMENT SYSTEM USING PYTHON

SETUP
1. Extract this ZIP file.
2. Open the extracted Library_Management_System folder in VS Code.
3. Open main.py.
4. Choose Terminal > New Terminal.
5. Run: python main.py
   If needed on Windows, try: py main.py
6. The GUI opens and library.db is created automatically.

BOOK MANAGEMENT
- Enter title, author, category and total copies; click Add Book.
- Select a row to edit it, then click Update Book.
- Select a row and click Delete Book. A book cannot be deleted while copies are issued.
- Search by title, author or category.
- Book ID is generated automatically and is not an ISBN.

ISSUE / RETURN
- Add a book first and note its Book ID.
- Enter Book ID, borrower name, roll number and date (YYYY-MM-DD).
- Click Issue Book. Available copies decrease by one.
- To return: select the issue record, enter return date in the Date field and click Return Selected Book.
- Status becomes Returned and available copies increase by one.

FILES
main.py: application code
Project_Report.md: project report
Viva_Questions.txt: viva preparation
library.db: created automatically when program runs

Keep library.db in the same folder as main.py. Do not delete it if you want to keep saved records.
