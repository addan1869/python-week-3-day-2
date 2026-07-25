class Library:

    def __init__(self):
        self.__books = 100

    def borrow(self):
        self.__books -= 1

    def show_books(self):
        print("Available Books:", self.__books)

l1 = Library()

l1.borrow()

l1.show_books()