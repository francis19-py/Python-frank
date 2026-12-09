'''
building a system that  allows a library to :
    Register books.
    Store and manage its collection.
    Display all available books.
    Search for books.
    Borrow and return books.
    Track book availability.

    identify the  objects 
       book  library member studentmember staffmember

       member as the base class -- studentmember and staffmember as the derived classes
       library as the main class that manages the collection of books and members
       book class to represent individual books in the library

       library_management/
│
├── main.py
│
├── models/
│   ├── __init__.py
│   ├── book.py
│   └── member.py
│
├── services/
│   ├── __init__.py
│   └── library.py
│
└── README.md

for now we'll work in one pytho file

book class has - title, author, isbn, is_available, borrow() and return_book() methods
'''

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = True

    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn}) - {'Available' if self.is_available else 'Not Available'}"


    def __repr__(self): 
        return f"Book('{self.title}', '{self.author}', '{self.isbn}')"

    def borrow_book(self):
        if self.is_available:
            self.is_available = False
            print(f"You have borrowed '{self.title}'")
        else:
            print(f"Sorry, '{self.title}' is currently unavailable.")

    def return_book(self):
        if not self.is_available:
            self.is_available = True
            print(f"You have returned '{self.title}'")
        else:
            print(f"'{self.title}' was not borrowed.")


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)
        print(f"'{book.title}' has been addeed succeessfuly")

    def remove_book(self, isbn):
        for b in self.books:
            if b.isbn == isbn:
                self.books.remove(b)
                print(f"'{b.title}' has been removed from the library.")
                return
        print(f"'{b.title}' is not in the library.")

    def register_member(self, member):
        self.members.append(member)
        print(f"Member '{member.name}' has been registered.")    

    def find_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None

    def display_books(self):
        if not self.books:
            print("No books available in the library.")
            return
        print(f"Books available in {self.name}:")
        for book in self.books:
            print(book)
    def borrow_book(self, member_id, isbn):
        try:
            m_id = (input("Enter the member's id: "))

            member = next((m for m in self.members if m.member_id == m_id), None)
            if not member:
                print(f"No member found with ID: {m_id}")
                return
        except ValueError:
            print("Invalid input. Please enter a valid member ID.")
            return
        try:
            b_isbn = (input("Enter the ISBN of the book you want to borrow: "))
            book = self.find_book(b_isbn)
            if not book:
                print(f"No book found with ISBN: {b_isbn}")
                return
            borrowed = False
            if book.is_available:
                book.borrow_book()
                borrowed = True
                member.borrowed_books.append(book)
            else:
                if borrowed:
                    print(f"You have successfully borrowed '{book.title}'.")
                print(f"Sorry, '{book.title}' is currently unavailable.")
        except ValueError:
            print("Invalid input. Please enter a valid ISBN.")
        else:
            print("borrowing process successful.")

        finally:
            print("Borrowing process completed.")
    def return_book(self, member_id, isbn):
        member = next((m for m in self.members if m.member_id == member_id), None)
        if not member:
            print(f"No member found with ID: {member_id}")
            return

        book = next((b for b in member.borrowed_books if b.isbn == isbn), None)
        if not book:
            print(f"No borrowed book found with ISBN: {isbn} for member ID: {member_id}")
            return

        book.return_book()
        member.borrowed_books.remove(book)        
class Member:
    def __init__(self, name, member_id):
        self.name = name
        self.member_id = member_id
        self.borrowed_books = []

    def __str__(self):
        return f"{self.name} (ID: {self.member_id})"

    def __repr__(self):
        return f"Member('{self.name}', '{self.member_id}')"

    def display_member(self):
        print(f"Member Name: {self.name}, Member ID: {self.member_id}") 

    def display_borrowed_books(self):
        print(f"\n{self.name} has borrowed the following books:")
        if not self.borrowed_books:
            print("No books borrowed.")
            return

        for book in self.borrowed_books:
            print(book)

class StudentMember(Member):
    def __init__(self, name, member_id, course, student_id):
        super().__init__(name, member_id)
        self.course = course
        self.student_id = student_id

    def __str__(self):
        return f"{self.name} (ID: {self.member_id}, Course: {self.course}, Student ID: {self.student_id})"

class StaffMember(Member):
    def __init__(self, name, member_id, department, staff_id):
        super().__init__(name, member_id)
        self.department = department
        self.staff_id = staff_id

    def __str__(self):
        return f"{self.name} (ID: {self.member_id}, Department: {self.department}, Staff ID: {self.staff_id})"

library = Library("Cooperative Library")

book1 = Book("Python Basics", "John Smith", "111")
book2 = Book("Python Advanced", "Jane Doe", "222")

library.add_book(book1)
library.add_book(book2)

student1 = StudentMember(
    "Francis", "M001", "Computer Science", "ST101"
)

staff1 = StaffMember(
    "Leon", "M002", "ICT", "SF201"
)

library.register_member(student1)
#library.register_member(staff1)

library.borrow_book("M001", "111")

print("\nBook status: ")
print(book1)

print("\n Member borrowng records: ")
student1.display_borrowed_books()
  # Student borrows a book
'''for member in library.members:
    print(member)'''

'''
library = Library("Cooperative Library")

book1 = Book("Python Basics", "John Smith", "111")
book2 = Book("Python Advanced", "Jane Doe", "222")

library.add_book(book1)
library.add_book(book2)

library.display_books()

found_book = library.find_book("111")

if found_book:
    print("\nFound:", found_book)
else:
    print("\nBook not found.")

library.remove_book(book2)

library.display_books()'''
'''
our aim
classDiagram
    class Library {
        books
        members
        borrow_book()
        return_book()
    }
    class Book {
        title
        isbn
        is_available
    }
    class Member {
        name
        member_id
        borrowed_books
    }
    Library o-- Book
    Library o-- Member
'''