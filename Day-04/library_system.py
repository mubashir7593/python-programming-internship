
from datetime import date, timedelta


class Book:
    def __init__(self, title, author, isbn, copies_total):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.copies_total = copies_total
        self.copies_available = copies_total

    def is_available(self):
        return self.copies_available > 0

    def borrow_copy(self):
        if not self.is_available():
            return False

        self.copies_available -= 1
        return True

    def return_copy(self):
        if self.copies_available < self.copies_total:
            self.copies_available += 1
            return True

        return False

    def __str__(self):
        return (
            f"{self.title} by {self.author} "
            f"(ISBN: {self.isbn}) | "
            f"Available: {self.copies_available}/{self.copies_total}"
        )


class Member:
    BORROWING_LIMIT = 3

    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

    def borrow_book(self, book, borrow_date=None):
        if len(self.borrowed_books) >= self.BORROWING_LIMIT:
            print(
                f"Borrowing failed: {self.name} has reached "
                f"the {self.BORROWING_LIMIT}-book limit."
            )
            return False

        if not book.is_available():
            print(f"Borrowing failed: '{book.title}' has no copies available.")
            return False

        if not book.borrow_copy():
            print(f"Borrowing failed: '{book.title}' is unavailable.")
            return False

        if borrow_date is None:
            borrow_date = date.today()

        due_date = borrow_date + timedelta(days=14)

        self.borrowed_books.append({
            "isbn": book.isbn,
            "title": book.title,
            "borrow_date": borrow_date,
            "due_date": due_date
        })

        print(
            f"Success: {self.name} borrowed '{book.title}'. "
            f"Due date: {due_date}"
        )
        return True

    def return_book(self, book):
        for loan in self.borrowed_books:
            if loan["isbn"] == book.isbn:
                if book.return_copy():
                    self.borrowed_books.remove(loan)
                    print(
                        f"Success: {self.name} returned '{book.title}'."
                    )
                    return True

        print(
            f"Return failed: {self.name} has not borrowed "
            f"'{book.title}'."
        )
        return False


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
        self.members = []

    def add_book(self, book):
        if any(existing.isbn == book.isbn for existing in self.books):
            print(f"Cannot add book: ISBN {book.isbn} already exists.")
            return False

        self.books.append(book)
        print(f"Book added: {book.title}")
        return True

    def register_member(self, member):
        if any(
            existing.member_id == member.member_id
            for existing in self.members
        ):
            print(
                f"Cannot register member: ID {member.member_id} "
                f"already exists."
            )
            return False

        self.members.append(member)
        print(f"Member registered: {member.name} ({member.member_id})")
        return True

    def borrow_book(self, member_id, isbn, borrow_date=None):
        member = next(
            (m for m in self.members if m.member_id == member_id),
            None
        )
        book = next(
            (b for b in self.books if b.isbn == isbn),
            None
        )

        if member is None:
            print(f"Borrowing failed: Member ID {member_id} not found.")
            return False

        if book is None:
            print(f"Borrowing failed: ISBN {isbn} not found.")
            return False

        return member.borrow_book(book, borrow_date)

    def return_book(self, member_id, isbn):
        member = next(
            (m for m in self.members if m.member_id == member_id),
            None
        )
        book = next(
            (b for b in self.books if b.isbn == isbn),
            None
        )

        if member is None:
            print(f"Return failed: Member ID {member_id} not found.")
            return False

        if book is None:
            print(f"Return failed: ISBN {isbn} not found.")
            return False

        return member.return_book(book)

    def search_books(self, keyword):
        keyword = keyword.strip().lower()

        results = [
            book for book in self.books
            if keyword in book.title.lower()
            or keyword in book.author.lower()
            or keyword in book.isbn.lower()
        ]

        print(f"\nSearch results for '{keyword}':")

        if not results:
            print("No matching books found.")
            return []

        for book in results:
            print(book)

        return results

    def overdue_report(self, today):
        print(f"\nOVERDUE REPORT - {today}")
        overdue_found = []

        for member in self.members:
            for loan in member.borrowed_books:
                if loan["due_date"] < today:
                    overdue_found.append({
                        "member": member.name,
                        "member_id": member.member_id,
                        "title": loan["title"],
                        "due_date": loan["due_date"]
                    })

        if not overdue_found:
            print("No overdue books.")
            return overdue_found

        for loan in overdue_found:
            print(
                f"Member: {loan['member']} ({loan['member_id']}) | "
                f"Book: {loan['title']} | "
                f"Due date: {loan['due_date']}"
            )

        return overdue_found


def main():
    library = Library("City Public Library")

    print("=" * 50)
    print(f"       {library.name.upper()}")
    print("=" * 50)

    # Add at least five fictional books
    books = [
        Book("Python Basics", "Ali Ahmed", "ISBN101", 1),
        Book("Learning OOP", "Sara Khan", "ISBN102", 2),
        Book("Data Science Guide", "Usman Malik", "ISBN103", 3),
        Book("Web Development", "Ayesha Noor", "ISBN104", 2),
        Book("Database Design", "Hamza Shah", "ISBN105", 2)
    ]

    print("\n--- ADDING BOOKS ---")
    for book in books:
        library.add_book(book)

    # Register three fictional members
    members = [
        Member("Ahmed Raza", "M001"),
        Member("Sara Ali", "M002"),
        Member("Usman Khan", "M003")
    ]

    print("\n--- REGISTERING MEMBERS ---")
    for member in members:
        library.register_member(member)

    print("\n--- SUCCESSFUL BORROWING ---")
    library.borrow_book("M001", "ISBN101")
    library.borrow_book("M001", "ISBN102")
    library.borrow_book("M001", "ISBN103")

    print("\n--- BORROWING LIMIT TEST ---")
    library.borrow_book("M001", "ISBN104")

    print("\n--- UNAVAILABLE BOOK TEST ---")
    library.borrow_book("M002", "ISBN101")

    print("\n--- RETURN BOOK TEST ---")
    library.return_book("M001", "ISBN102")

    print("\n--- INVALID RETURN TEST ---")
    library.return_book("M002", "ISBN102")

    print("\n--- UNKNOWN MEMBER / BOOK TEST ---")
    library.borrow_book("M999", "ISBN101")
    library.borrow_book("M002", "ISBN999")

    print("\n--- SEARCH BOOKS ---")
    library.search_books("python")

    print("\n--- OVERDUE LOAN TEST ---")
    old_borrow_date = date.today() - timedelta(days=20)
    library.borrow_book("M003", "ISBN104", old_borrow_date)

    # Report uses today's date, so the 20-day-old loan is overdue.
    library.overdue_report(date.today())

    print("\n--- FINAL BOOK INVENTORY ---")
    for book in library.books:
        print(book)

    print("\nDemo completed successfully.")


if __name__ == "__main__":
    main()


