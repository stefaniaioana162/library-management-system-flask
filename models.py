
class Category:
    """
    Represents a book category.

    Attributes:
        category_id (int): The unique ID of the category.
        name (str): The category name.
    """

    def __init__(self, category_id: int, name: str) -> None:
        self.category_id = category_id
        self.name = name

    def __str__(self) -> str:
        return f"{self.category_id}. {self.name}"


class Genre:
    """
    Represents a book genre.

    Attributes:
        genre_id (int): The unique ID of the genre.
        name (str): The genre name.
    """

    def __init__(self, genre_id: int, name: str) -> None:
        self.genre_id = genre_id
        self.name = name

    def __str__(self) -> str:
        return f"{self.genre_id}. {self.name}"


class User:
    """
    Represents a library user.

    Attributes:
        user_id (int): The unique ID of the user.
        name (str): The user's full name.
        email (str): The user's email address.
    """

    def __init__(self, user_id: int, name: str, email: str) -> None:
        self.user_id = user_id
        self.name = name
        self.email = email

    def __str__(self) -> str:
        return f"{self.user_id}. {self.name} - {self.email}"


class Book:
    """
    Represents a book from the library.

    Attributes:
        book_id (int): The unique ID of the book.
        title (str): The book title.
        author (str): The book author.
        category_id (int | None): The category ID linked to this book.
        genre_id (int | None): The genre ID linked to this book.
        year (int | None): The publication year.
        image_path (str | None): The path to the book image.
        description (str | None): A short book description.
        available (int): 1 if the book is available, 0 if it is borrowed.
    """

    def __init__(
        self,
        book_id: int,
        title: str,
        author: str,
        category_id: int | None = None,
        genre_id: int | None = None,
        year: int | None = None,
        image_path: str | None = None,
        description: str | None = None,
        available: int = 1
    ) -> None:
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category_id = category_id
        self.genre_id = genre_id
        self.year = year
        self.image_path = image_path
        self.description = description
        self.available = available

    def __str__(self) -> str:
        status = "Available" if self.available else "Borrowed"
        return f"{self.book_id}. {self.title} by {self.author} ({status})"


class Borrowing:
    """
    Represents a borrowing record.

    Attributes:
        borrowing_id (int): The unique ID of the borrowing record.
        user_id (int): The ID of the user who borrowed the book.
        book_id (int): The ID of the borrowed book.
        borrow_date (str): The date when the book was borrowed.
        return_date (str | None): The date when the book was returned.
        returned (int): 1 if the book was returned, 0 if it is still borrowed.
    """

    def __init__(
        self,
        borrowing_id: int,
        user_id: int,
        book_id: int,
        borrow_date: str,
        return_date: str | None = None,
        returned: int = 0
    ) -> None:
        self.borrowing_id = borrowing_id
        self.user_id = user_id
        self.book_id = book_id
        self.borrow_date = borrow_date
        self.return_date = return_date
        self.returned = returned

    def __str__(self) -> str:
        status = "Returned" if self.returned else "Not returned"
        return f"{self.borrowing_id}. User {self.user_id} borrowed Book {self.book_id} - {status}"


class Rating:
    """
    Represents a rating and optional review for a book.

    Attributes:
        rating_id (int): The unique ID of the rating.
        user_id (int): The ID of the user who rated the book.
        book_id (int): The ID of the rated book.
        rating (int): The rating value from 1 to 5.
        review (str | None): Optional written review.
    """

    def __init__(
        self,
        rating_id: int,
        user_id: int,
        book_id: int,
        rating: int,
        review: str | None = None
    ) -> None:
        self.rating_id = rating_id
        self.user_id = user_id
        self.book_id = book_id
        self.rating = rating
        self.review = review

    def __str__(self) -> str:
        return f"{self.rating_id}. Book {self.book_id} rated {self.rating}/5 by User {self.user_id}"