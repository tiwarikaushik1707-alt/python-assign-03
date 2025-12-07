import json
import logging
from pathlib import Path
from .book import Book

# Logging Configuration
logging.basicConfig(
    filename="library.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

class LibraryInventory:
    def __init__(self, file_path="catalog.json"):
        self.file_path = Path(file_path)
        self.books = []
        self.load_data()

    def load_data(self):
        try:
            if self.file_path.exists():
                with open(self.file_path, "r") as file:
                    data = json.load(file)
                    for book_info in data:
                        book = Book(
                            book_info["title"],
                            book_info["author"],
                            book_info["isbn"],
                            book_info["status"]
                        )
                        self.books.append(book)
            logging.info("Catalog loaded successfully.")
        except FileNotFoundError:
            logging.error("Catalog file not found.")
            self.books = []
        except json.JSONDecodeError:
            logging.error("Catalog file is corrupted. Resetting books list.")
            self.books = []

    def save_data(self):
        data = [book.to_dict() for book in self.books]
        with open(self.file_path, "w") as file:
            json.dump(data, file, indent=4)

    def add_book(self, title, author, isbn):
        book = Book(title, author, isbn)
        self.books.append(book)
        self.save_data()
        logging.info(f"Added book: {title} - {isbn}")
        print("Book added successfully.")

    def search_by_title(self, title):
        return [book for book in self.books if title.lower() in book.title.lower()]

    def search_by_isbn(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None

    def display_all(self):
        if not self.books:
            print("No books in inventory.")
        else:
            for book in self.books:
                print(book)

    def issue_book(self, isbn):
        book = self.search_by_isbn(isbn)
        if book and book.issue():
            self.save_data()
            logging.info(f"Issued book: {isbn}")
            print("Book issued successfully.")
        else:
            logging.error(f"Issue failed - ISBN not found or unavailable: {isbn}")
            print("Book not available or not found.")

    def return_book(self, isbn):
        book = self.search_by_isbn(isbn)
        if book and book.return_book():
            self.save_data()
            logging.info(f"Returned book: {isbn}")
            print("Book returned successfully.")
        else:
            logging.error(f"Return failed - Invalid operation: {isbn}")
            print("Invalid operation. Book might not be issued.")
