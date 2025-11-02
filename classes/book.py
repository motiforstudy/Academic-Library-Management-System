class Book:

    def __init__(self, title : str, author : str, isbn : str, is_available : bool = True):
        self.title = title
        self. author = author
        self.isbn = isbn
        self.is_available = is_available


    def get_details(self) -> str:
        return f"the title: {self.title}, the author: {self.author}, the isbn: {self.isbn}, is available: {self.is_available}"

