class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def __str__(self):
        return f"{self.title} by {self.author} contains {self.pages} pages"

    def __repr__(self):
        return f"Book('{self.title}', '{self.author}', {self.pages})"

    def __len__(self):
        return self.pages

    def __eq__(self, other):
        if not isinstance(other, Book):
            return NotImplemented

        return self.title == other.title and self.author == other.author and self.pages == other.pages  

book1 = Book("python basics", "john smith", 300)
book2 = Book("python basics", "john smith", 300)
book3 = Book("python advanced", "jane doe", 400)


print(book1)
print(repr(book1))
print(len(book1))

print(book1 == book2)  # True
print(book1 == book3)  # False