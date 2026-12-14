import sqlite3
import tkinter as tk
from tkinter import ttk, messagebox

DB = "library.db"

class LibraryApp:
    def __init__(self, root):
        self.root = root
        root.title(" Anant's Library ")
        root.geometry("1050x680") 
        root.configure(bg="#eef2f7")
        self.book_id = None
        self.issue_id = None 
        self.create_db()
        self.build_ui()
        self.refresh_books()
        self.refresh_issues()

    def db(self):
        return sqlite3.connect(DB)

    def create_db(self):
        with self.db() as con:
            con.execute("""CREATE TABLE IF NOT EXISTS books(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL, author TEXT NOT NULL,
                category TEXT NOT NULL, total INTEGER NOT NULL,
                available INTEGER NOT NULL)""")
            con.execute("""CREATE TABLE IF NOT EXISTS issues(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                book_id INTEGER NOT NULL, borrower TEXT NOT NULL,
                roll TEXT NOT NULL, issue_date TEXT NOT NULL,
                return_date TEXT, status TEXT NOT NULL DEFAULT 'Issued')""")

    def button(self, parent, text, command, color="#245b86"):
        return tk.Button(parent, text=text, command=command, bg=color, fg="white",
                         relief="flat", padx=12, pady=7, font=("Arial", 9, "bold"))

    def build_ui(self):
        tk.Label(self.root, text=" ANANT'S LIBRARY ", bg="#243b55",
                 fg="white", font=("Arial", 21, "bold"), pady=16).pack(fill="x")
        tabs = ttk.Notebook(self.root)
        tabs.pack(fill="both", expand=True, padx=14, pady=14)
        self.book_tab = tk.Frame(tabs, bg="#eef2f7")
        self.issue_tab = tk.Frame(tabs, bg="#eef2f7")
        tabs.add(self.book_tab, text="Book Management")
        tabs.add(self.issue_tab, text="Issue / Return")
        self.build_book_tab()
        self.build_issue_tab()

    def make_form(self, parent, fields):
        frame = tk.LabelFrame(parent, text=" Details ", bg="white",
                              font=("Arial", 11, "bold"), padx=12, pady=10)
        frame.pack(fill="x", padx=9, pady=9)
        variables = []
        for i, (label, width) in enumerate(fields):
            var = tk.StringVar()
            variables.append(var)
            r, c = divmod(i, 2)
            c *= 2
            tk.Label(frame, text=label, bg="white").grid(row=r, column=c, sticky="w", padx=6, pady=7)
            ttk.Entry(frame, textvariable=var, width=width).grid(row=r, column=c+1, sticky="ew", padx=6, pady=7)
        frame.columnconfigure(1, weight=1)
        frame.columnconfigure(3, weight=1)
        return variables

    def make_table(self, parent, columns, headings, widths):
        wrap = tk.Frame(parent, bg="white")
        wrap.pack(fill="both", expand=True, padx=9, pady=8)
        tree = ttk.Treeview(wrap, columns=columns, show="headings", selectmode="browse")
        for col, heading, width in zip(columns, headings, widths):
            tree.heading(col, text=heading)
            tree.column(col, width=width, anchor="center")
        scroll = ttk.Scrollbar(wrap, orient="vertical", command=tree.yview)
        tree.configure(yscrollcommand=scroll.set)
        tree.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        return tree

    def build_book_tab(self):
        self.title, self.author, self.category, self.total = self.make_form(
            self.book_tab, [("Book Title", 32), ("Author", 28), ("Category", 25), ("Total Copies", 20)])
        actions = tk.Frame(self.book_tab, bg="#eef2f7")
        actions.pack(fill="x", padx=9)
        for text, cmd, color in [
            ("Add Book", self.add_book, "#287a46"),
            ("Update Book", self.update_book, "#2369a8"),
            ("Delete Book", self.delete_book, "#b83b3b"),
            ("Clear", self.clear_book, "#626b73")]:
            self.button(actions, text, cmd, color).pack(side="left", padx=4, pady=4)
        search = tk.Frame(self.book_tab, bg="#eef2f7")
        search.pack(fill="x", padx=9, pady=5)
        tk.Label(search, text="Search title / author / category:", bg="#eef2f7").pack(side="left")
        self.book_query = tk.StringVar()
        entry = ttk.Entry(search, textvariable=self.book_query, width=30)
        entry.pack(side="left", padx=8)
        entry.bind("<KeyRelease>", self.search_books)
        self.button(search, "Show All", self.show_books).pack(side="left")
        self.books = self.make_table(self.book_tab,
            ("id","title","author","category","total","available"),
            ("ID","Title","Author","Category","Total","Available"),
            (50,230,180,140,80,90))
        self.books.bind("<<TreeviewSelect>>", self.pick_book)

    def build_issue_tab(self):
        self.issue_book, self.borrower, self.roll, self.date = self.make_form(
            self.issue_tab, [("Book ID", 20), ("Borrower Name", 30),
                             ("Borrower Roll No.", 25), ("Date (YYYY-MM-DD)", 20)])
        actions = tk.Frame(self.issue_tab, bg="#eef2f7")
        actions.pack(fill="x", padx=9)
        self.button(actions, "Issue Book", self.issue, "#287a46").pack(side="left", padx=4, pady=4)
        self.button(actions, "Return Selected Book", self.return_book, "#2369a8").pack(side="left", padx=4, pady=4)
        self.button(actions, "Clear", self.clear_issue, "#626b73").pack(side="left", padx=4, pady=4)
        search = tk.Frame(self.issue_tab, bg="#eef2f7")
        search.pack(fill="x", padx=9, pady=5)
        tk.Label(search, text="Search borrower / book ID:", bg="#eef2f7").pack(side="left")
        self.issue_query = tk.StringVar()
        entry = ttk.Entry(search, textvariable=self.issue_query, width=30)
        entry.pack(side="left", padx=8)
        entry.bind("<KeyRelease>", self.search_issues)
        self.button(search, "Show All", self.show_issues).pack(side="left")
        self.issues = self.make_table(self.issue_tab,
            ("id","book_id","borrower","roll","issue_date","return_date","status"),
            ("Issue ID","Book ID","Borrower","Roll No.","Issue Date","Return Date","Status"),
            (70,70,170,100,120,120,90))
        self.issues.bind("<<TreeviewSelect>>", self.pick_issue)

    def add_book(self):
        values = [v.get().strip() for v in (self.title,self.author,self.category,self.total)]
        if not all(values):
            messagebox.showwarning("Missing details", "Fill all book fields.")
            return
        try:
            qty = int(values[3])
            if qty < 0: raise ValueError
        except ValueError:
            messagebox.showwarning("Invalid quantity", "Total copies must be a whole number 0 or greater.")
            return
        with self.db() as con:
            con.execute("INSERT INTO books(title,author,category,total,available) VALUES(?,?,?,?,?)",
                        (*values[:3], qty, qty))
        self.clear_book()
        self.refresh_books()
        messagebox.showinfo("Saved", "Book added successfully.")

    def refresh_books(self, rows=None):
        self.books.delete(*self.books.get_children())
        if rows is None:
            with self.db() as con:
                rows = con.execute("SELECT id,title,author,category,total,available FROM books ORDER BY id DESC").fetchall()
        for row in rows: self.books.insert("", "end", values=row)

    def search_books(self, event=None):
        q = "%" + self.book_query.get().strip() + "%"
        with self.db() as con:
            rows = con.execute("""SELECT id,title,author,category,total,available FROM books
                WHERE title LIKE ? OR author LIKE ? OR category LIKE ? ORDER BY id DESC""",(q,q,q)).fetchall()
        self.refresh_books(rows)

    def show_books(self):
        self.book_query.set("")
        self.refresh_books()

    def pick_book(self, event=None):
        selected = self.books.selection()
        if not selected: return
        row = self.books.item(selected[0], "values")
        self.book_id = int(row[0])
        for var, value in zip((self.title,self.author,self.category,self.total), row[1:5]):
            var.set(value)

    def update_book(self):
        if self.book_id is None:
            messagebox.showwarning("Select book", "Select a book from the table first.")
            return
        values = [v.get().strip() for v in (self.title,self.author,self.category,self.total)]
        if not all(values):
            messagebox.showwarning("Missing details", "Fill all book fields.")
            return
        try:
            total = int(values[3])
            if total < 0: raise ValueError
        except ValueError:
            messagebox.showwarning("Invalid quantity", "Total copies must be 0 or greater.")
            return
        with self.db() as con:
            old_total, old_available = con.execute("SELECT total,available FROM books WHERE id=?",(self.book_id,)).fetchone()
            borrowed = old_total - old_available
            if total < borrowed:
                messagebox.showwarning("Quantity too small", f"{borrowed} copies are currently issued.")
                return
            con.execute("""UPDATE books SET title=?,author=?,category=?,total=?,available=? WHERE id=?""",
                        (*values[:3],total,total-borrowed,self.book_id))
        self.clear_book()
        self.refresh_books()
        messagebox.showinfo("Updated", "Book details updated.")

    def delete_book(self):
        if self.book_id is None:
            messagebox.showwarning("Select book", "Select a book from the table first.")
            return
        with self.db() as con:
            active = con.execute("SELECT COUNT(*) FROM issues WHERE book_id=? AND status='Issued'",(self.book_id,)).fetchone()[0]
            if active:
                messagebox.showwarning("Book issued", "Return all copies before deleting this book.")
                return
        if messagebox.askyesno("Confirm", "Delete selected book?"):
            with self.db() as con: con.execute("DELETE FROM books WHERE id=?",(self.book_id,))
            self.clear_book()
            self.refresh_books()

    def clear_book(self):
        for var in (self.title,self.author,self.category,self.total): var.set("")
        self.book_id = None
        self.books.selection_remove(self.books.selection())

    def issue(self):
        bid, name, roll, date = [v.get().strip() for v in (self.issue_book,self.borrower,self.roll,self.date)]
        if not all([bid,name,roll,date]):
            messagebox.showwarning("Missing details", "Fill all issue fields.")
            return
        try: bid = int(bid)
        except ValueError:
            messagebox.showwarning("Invalid ID", "Book ID must be a number.")
            return
        with self.db() as con:
            row = con.execute("SELECT available FROM books WHERE id=?",(bid,)).fetchone()
            if row is None:
                messagebox.showerror("Not found", "No book exists with this ID.")
                return
            if row[0] < 1:
                messagebox.showwarning("Unavailable", "No copies are currently available.")
                return
            con.execute("""INSERT INTO issues(book_id,borrower,roll,issue_date,status)
                           VALUES(?,?,?,?, 'Issued')""",(bid,name,roll,date))
            con.execute("UPDATE books SET available=available-1 WHERE id=?",(bid,))
        self.clear_issue()
        self.refresh_books()
        self.refresh_issues()
        messagebox.showinfo("Issued", "Book issued successfully.")

    def refresh_issues(self, rows=None):
        self.issues.delete(*self.issues.get_children())
        if rows is None:
            with self.db() as con:
                rows = con.execute("""SELECT id,book_id,borrower,roll,issue_date,
                    COALESCE(return_date,''),status FROM issues ORDER BY id DESC""").fetchall()
        for row in rows: self.issues.insert("", "end", values=row)

    def search_issues(self, event=None):
        q = "%" + self.issue_query.get().strip() + "%"
        with self.db() as con:
            rows = con.execute("""SELECT id,book_id,borrower,roll,issue_date,
                COALESCE(return_date,''),status FROM issues
                WHERE borrower LIKE ? OR roll LIKE ? OR CAST(book_id AS TEXT) LIKE ?
                ORDER BY id DESC""",(q,q,q)).fetchall()
        self.refresh_issues(rows)

    def show_issues(self):
        self.issue_query.set("")
        self.refresh_issues()

    def pick_issue(self, event=None):
        selected = self.issues.selection()
        if selected: self.issue_id = int(self.issues.item(selected[0],"values")[0])

    def return_book(self):
        if self.issue_id is None:
            messagebox.showwarning("Select issue", "Select an issue record from the table.")
            return
        return_date = self.date.get().strip()
        if not return_date:
            messagebox.showwarning("Return date", "Enter the return date in the Date field.")
            return
        with self.db() as con:
            row = con.execute("SELECT book_id,status FROM issues WHERE id=?",(self.issue_id,)).fetchone()
            if row is None or row[1] == "Returned":
                messagebox.showinfo("Already returned", "This issue is already returned or unavailable.")
                return
            con.execute("UPDATE issues SET status='Returned',return_date=? WHERE id=?",(return_date,self.issue_id))
            con.execute("UPDATE books SET available=available+1 WHERE id=?",(row[0],))
        self.issue_id = None
        self.clear_issue()
        self.refresh_books()
        self.refresh_issues()
        messagebox.showinfo("Returned", "Book returned successfully.")

    def clear_issue(self):
        for var in (self.issue_book,self.borrower,self.roll,self.date): var.set("")
        self.issue_id = None
        self.issues.selection_remove(self.issues.selection ())


if __name__ == "__main__":
    window = tk.Tk()
    app = LibraryApp(window)
    window.mainloop()
