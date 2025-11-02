from user import User
from book import Book
from logger import Logger
from systemAdmain import SystemAdmin


class Library:

    max_borrow_days = 14

    def __init__(self, books : dict[str, Book], users : dict[str, User]):
        self.books = books
        self.users = users


    def register_user(self, user : User) -> None:
        self.users["user"] = user


    def add_book (self, book : Book) -> None:
        self.books["book"] = book


    def perform_borrow (self, user_id : str, isbn : str) -> None:
        if user_id in self.users:
            print("the user in the system")
        else:
            print("the user isn't in the system")

        if isbn in self.books:
            print("the book in the system")
        else:
            print("the book isn't in the system")

        if self.books.is_available:
            print("the book is available")
        else:
            print("the book is not available")

        self.users[user_id].borrowed_books = isbn
        self.books.is_available = False

        Logger.log_action("BORROW", self.users[user_id], self.books[isbn])
        SystemAdmin.update_transactions_count()


    def perform_return(self, user_id, isbn):
        if user_id in self.users:
            print("the user in the system")
        else:
            print("the user isn't in the system")

        if isbn in self.books:
            print("the book in the system")
        else:
            print("the book isn't in the system")

        self.users[user_id].borrowed_books = isbn
        self.books.is_available = True

        Logger.log_action("RETURN", self.users[user_id], self.books[isbn])
        SystemAdmin.update_transactions_count()