class Book:
    def __init__(self, title, author, isbn, status="Available"):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.status = status

    def issue(self):
        if self.status == "Available":
            self.status = "Issued"
            return True
        return False

    def return_book(self):
        if self.status == "Issued":
            self.status = "Available"
            return True
        return False

    def is_available(self):
        return self.status == "Available"

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "isbn": self.isbn,
            "status": self.status
        }

    def __str__(self):
        return f"{self.title} by {self.author} (ISBN: {self.isbn}) - {self.status}"
