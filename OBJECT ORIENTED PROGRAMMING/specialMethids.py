#these are built in methods that allow your objects to interact naturally with python operations
'''
__init__() : initializes an object when it is created
__str__() : returns a string representation of the object
__repr__() : returns a string representation of the object that is more for developers
__len__() : returns the length of the object
__add__() : allows you to define how the + operator works for your object
__sub__() : allows you to define how the - operator works for your object
__mul__() : allows you to define how the * operator works for your object   
__
__eq__() : allows you to define how the == operator works for your object
__lt__() : allows you to define how the < operator works for your object
__gt__() : allows you to define how the > operator works for your object        



'''
class Book:
    def __init__(self, title, author, pages):
        self.title =title
        self.author = author
        self.pages = pages

    def __str__(self):#human readable representation of the object
        return f"{self.title} by {self.author} contains {self.pages} pages"

    def __repr__(self):#developer readable representation of the object
        return f"Book('{self.title}', '{self.author}', {self.pages})"

    def __len__(self):#must be a positive integer, returns the length of the object
        return self.pages
    
book1 = Book("The Great Gatsby", "F. Scott Fitzgerald", 180)
print(str(book1))
print(repr(book1))
print(len(book1))


'''
Without __eq__(), Python normally compares whether the two variables refer to the same object, rather than whether their contents match.
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def __eq__(self, other):
        return self.title == other.title and self.author == other.author

book1 = Book("python basics", "john smith")
book2 = Book("python basics", "john smith")
book3 = Book("python advanced", "jane doe")

print(book1 == book2)  # True
print(book1 == book3)  # False  

'''
