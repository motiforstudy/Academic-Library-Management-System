from classes.book import Book
from classes.user import User
from classes.library import Library


book_1 = Book("harry potter", "j.k.rowling", "aaaaa")
book_2 = Book("henry", "dan", "bbbbb")
book_3 = Book("hey", "bye", "ccccc")
user_1 = User("aaa", "moti", [])
user_2 = User("bbb", "meni", [])
create_library = Library({}, {})
update_the_library_book_1 = create_library.add_book(book_1)