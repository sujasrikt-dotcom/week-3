class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(book, "added successfully")

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(book, "removed successfully")
        else:
            print("Book not found")

    def issue_book(self, book):
        if book in self.books:
            self.books.remove(book)
            print(book, "issued successfully")
        else:
            print("Book not available")

    def return_book(self, book):
        self.books.append(book)
        print(book, "returned successfully")

    def display_books(self):
        print("Available Books:", self.books)


lib = Library()

lib.add_book("Python")
lib.add_book("Java")
lib.display_books()

lib.issue_book("Python")
lib.display_books()

lib.return_book("Python")
lib.display_books()