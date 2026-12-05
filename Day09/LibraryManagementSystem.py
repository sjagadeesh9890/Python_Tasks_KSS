# A library stores information about books and digital books. Create a base class Book with a constructor to initialize book details. Create a derived class EBook that adds file size information.
class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def display_details(self):
        print(f"Title {self.title}")
        print(f"Author {self.author}")


class EBook(Book):
    def __init__(self, title, author, file_size_mb):
        super().__init__(title, author)
        self.file_size_mb = file_size_mb

    def display_details(self):
        super().display_details()
        print(f"File size {self.file_size_mb} MB")


ebook = EBook("Learning Python", "A. Sharma", 4.5)
ebook.display_details()
