from database import Database
from datetime import datetime

class Author:
    def __init__(self, name, birth_year, nationality, id=None):
        self.id = id
        self.name = name
        self.birth_year = birth_year
        self.nationality = nationality

    @classmethod
    def create_table(cls):
        pass

    def save(self):
        pass

class Book:
    def __init__(self, title, author_id, isbn, year, id=None):
        self.id = id
        self.title = title
        self.author_id = author_id
        self.isbn = isbn
        self.year = year

    def validate(self):
        """
        Exercise 3: Business logic validation.
        """
        pass

    @classmethod
    def create_table(cls):
        pass

    @classmethod
    def find_all(cls):
        """
        Exercise 5: Using JOIN to get Author Name.
        """
        pass