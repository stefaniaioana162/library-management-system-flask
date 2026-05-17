
import sqlite3
from datetime import date
from sqlite3 import Row
from typing import Union

from database import get_connection


def add_category(name: str) -> str:
    """
    Add a new category to the database.

    Args:
        name (str): The category name.

    Returns:
        str: A success or error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO categories (name) VALUES (?)",
            (name,)
        )

        connection.commit()
        connection.close()
        return "Category added successfully."

    except sqlite3.IntegrityError:
        return "Error: This category already exists."
    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def add_genre(name: str) -> str:
    """
    Add a new genre to the database.

    Args:
        name (str): The genre name.

    Returns:
        str: A success or error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO genres (name) VALUES (?)",
            (name,)
        )

        connection.commit()
        connection.close()
        return "Genre added successfully."

    except sqlite3.IntegrityError:
        return "Error: This genre already exists."
    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def add_user(name: str, email: str) -> str:
    """
    Add a new library user to the database.

    Args:
        name (str): The user's full name.
        email (str): The user's email address.

    Returns:
        str: A success or error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO users (name, email) VALUES (?, ?)",
            (name, email)
        )

        connection.commit()
        connection.close()
        return "User added successfully."

    except sqlite3.IntegrityError:
        return "Error: This email already exists."
    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def get_all_categories() -> Union[list[Row], str]:
    """
    Get all categories from the database.

    Returns:
        Union[list[Row], str]: A list of category rows or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM categories ORDER BY id")
        categories = cursor.fetchall()

        connection.close()
        return categories

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def get_all_genres() -> Union[list[Row], str]:
    """
    Get all genres from the database.

    Returns:
        Union[list[Row], str]: A list of genre rows or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM genres ORDER BY id")
        genres = cursor.fetchall()

        connection.close()
        return genres

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def get_all_users() -> Union[list[Row], str]:
    """
    Get all users from the database.

    Returns:
        Union[list[Row], str]: A list of user rows or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT * FROM users ORDER BY id")
        users = cursor.fetchall()

        connection.close()
        return users

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def add_book(
    title: str,
    author: str,
    category_id: int,
    genre_id: int,
    year: int | None = None,
    image_path: str | None = None,
    description: str | None = None
) -> str:
    """
    Add a new book to the database.

    Args:
        title (str): The book title.
        author (str): The book author.
        category_id (int): The category ID linked to the book.
        genre_id (int): The genre ID linked to the book.
        year (int | None): The publication year.
        image_path (str | None): The path to the book image.
        description (str | None): A short book description.

    Returns:
        str: A success or error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            INSERT INTO books
            (title, author, category_id, genre_id, year, image_path, description, available)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (title, author, category_id, genre_id, year, image_path, description, 1)
        )

        connection.commit()
        connection.close()
        return "Book added successfully."

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def get_all_books() -> Union[list[Row], str]:
    """
    Get all books from the database, including category and genre names.

    Returns:
        Union[list[Row], str]: A list of book rows or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                books.id,
                books.title,
                books.author,
                books.year,
                books.image_path,
                books.description,
                books.available,
                categories.name AS category,
                genres.name AS genre
            FROM books
            LEFT JOIN categories ON books.category_id = categories.id
            LEFT JOIN genres ON books.genre_id = genres.id
            ORDER BY books.id
        """)

        books = cursor.fetchall()
        connection.close()
        return books

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def get_available_books() -> Union[list[Row], str]:
    """
    Get only the books that are currently available.

    Returns:
        Union[list[Row], str]: A list of available book rows or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                books.id,
                books.title,
                books.author,
                books.year,
                books.image_path,
                books.description,
                books.available,
                categories.name AS category,
                genres.name AS genre
            FROM books
            LEFT JOIN categories ON books.category_id = categories.id
            LEFT JOIN genres ON books.genre_id = genres.id
            WHERE books.available = 1
            ORDER BY books.id
        """)

        books = cursor.fetchall()
        connection.close()
        return books

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def search_books_by_title(title: str) -> Union[list[Row], str]:
    """
    Search books by title.

    Args:
        title (str): The title or part of the title to search for.

    Returns:
        Union[list[Row], str]: A list of matching book rows or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                books.id,
                books.title,
                books.author,
                books.year,
                books.image_path,
                books.description,
                books.available,
                categories.name AS category,
                genres.name AS genre
            FROM books
            LEFT JOIN categories ON books.category_id = categories.id
            LEFT JOIN genres ON books.genre_id = genres.id
            WHERE books.title LIKE ?
            ORDER BY books.id
        """, (f"%{title}%",))

        books = cursor.fetchall()
        connection.close()
        return books

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def search_books_by_author(author: str) -> Union[list[Row], str]:
    """
    Search books by author.

    Args:
        author (str): The author name or part of the author name.

    Returns:
        Union[list[Row], str]: A list of matching book rows or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                books.id,
                books.title,
                books.author,
                books.year,
                books.image_path,
                books.description,
                books.available,
                categories.name AS category,
                genres.name AS genre
            FROM books
            LEFT JOIN categories ON books.category_id = categories.id
            LEFT JOIN genres ON books.genre_id = genres.id
            WHERE books.author LIKE ?
            ORDER BY books.id
        """, (f"%{author}%",))

        books = cursor.fetchall()
        connection.close()
        return books

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def filter_books_by_category(category_id: int) -> Union[list[Row], str]:
    """
    Filter books by category ID.

    Args:
        category_id (int): The category ID.

    Returns:
        Union[list[Row], str]: A list of matching book rows or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                books.id,
                books.title,
                books.author,
                books.year,
                books.image_path,
                books.description,
                books.available,
                categories.name AS category,
                genres.name AS genre
            FROM books
            LEFT JOIN categories ON books.category_id = categories.id
            LEFT JOIN genres ON books.genre_id = genres.id
            WHERE books.category_id = ?
            ORDER BY books.id
        """, (category_id,))

        books = cursor.fetchall()
        connection.close()
        return books

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def filter_books_by_genre(genre_id: int) -> Union[list[Row], str]:
    """
    Filter books by genre ID.

    Args:
        genre_id (int): The genre ID.

    Returns:
        Union[list[Row], str]: A list of matching book rows or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                books.id,
                books.title,
                books.author,
                books.year,
                books.image_path,
                books.description,
                books.available,
                categories.name AS category,
                genres.name AS genre
            FROM books
            LEFT JOIN categories ON books.category_id = categories.id
            LEFT JOIN genres ON books.genre_id = genres.id
            WHERE books.genre_id = ?
            ORDER BY books.id
        """, (genre_id,))

        books = cursor.fetchall()
        connection.close()
        return books

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def update_book(
    book_id: int,
    title: str,
    author: str,
    category_id: int,
    genre_id: int,
    year: int | None = None,
    image_path: str | None = None,
    description: str | None = None
) -> str:
    """
    Update an existing book.

    Args:
        book_id (int): The ID of the book to update.
        title (str): The new title.
        author (str): The new author.
        category_id (int): The new category ID.
        genre_id (int): The new genre ID.
        year (int | None): The new publication year.
        image_path (str | None): The new image path.
        description (str | None): The new description.

    Returns:
        str: A success or error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            UPDATE books
            SET title = ?,
                author = ?,
                category_id = ?,
                genre_id = ?,
                year = ?,
                image_path = ?,
                description = ?
            WHERE id = ?
            """,
            (title, author, category_id, genre_id, year, image_path, description, book_id)
        )

        connection.commit()
        affected_rows = cursor.rowcount
        connection.close()

        if affected_rows == 0:
            return "Error: Book not found."

        return "Book updated successfully."

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def delete_book(book_id: int) -> str:
    """
    Delete a book from the database.

    Args:
        book_id (int): The ID of the book to delete.

    Returns:
        str: A success or error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "DELETE FROM books WHERE id = ?",
            (book_id,)
        )

        connection.commit()
        affected_rows = cursor.rowcount
        connection.close()

        if affected_rows == 0:
            return "Error: Book not found."

        return "Book deleted successfully."

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def borrow_book(user_id: int, book_id: int) -> str:
    """
    Borrow an available book for a specific user.

    Args:
        user_id (int): The ID of the user borrowing the book.
        book_id (int): The ID of the book being borrowed.

    Returns:
        str: A success or error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT available FROM books WHERE id = ?",
            (book_id,)
        )
        book = cursor.fetchone()

        if book is None:
            connection.close()
            return "Error: Book not found."

        if book["available"] == 0:
            connection.close()
            return "Error: Book is not available."

        cursor.execute(
            "SELECT id FROM users WHERE id = ?",
            (user_id,)
        )
        user = cursor.fetchone()

        if user is None:
            connection.close()
            return "Error: User not found."

        today = date.today().isoformat()

        cursor.execute(
            """
            INSERT INTO borrowings (user_id, book_id, borrow_date, returned)
            VALUES (?, ?, ?, ?)
            """,
            (user_id, book_id, today, 0)
        )

        cursor.execute(
            "UPDATE books SET available = 0 WHERE id = ?",
            (book_id,)
        )

        connection.commit()
        connection.close()
        return "Book borrowed successfully."

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def return_book(book_id: int) -> str:
    """
    Return a borrowed book.

    Args:
        book_id (int): The ID of the book being returned.

    Returns:
        str: A success or error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT id FROM borrowings
            WHERE book_id = ? AND returned = 0
            ORDER BY id DESC
            LIMIT 1
            """,
            (book_id,)
        )
        borrowing = cursor.fetchone()

        if borrowing is None:
            connection.close()
            return "Error: No active borrowing found for this book."

        today = date.today().isoformat()

        cursor.execute(
            """
            UPDATE borrowings
            SET return_date = ?, returned = 1
            WHERE id = ?
            """,
            (today, borrowing["id"])
        )

        cursor.execute(
            "UPDATE books SET available = 1 WHERE id = ?",
            (book_id,)
        )

        connection.commit()
        connection.close()
        return "Book returned successfully."

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def get_active_borrowings() -> Union[list[Row], str]:
    """
    Get all currently active borrowings.

    Returns:
        Union[list[Row], str]: A list of active borrowing rows or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                borrowings.id,
                users.name AS user_name,
                books.title AS book_title,
                borrowings.borrow_date
            FROM borrowings
            JOIN users ON borrowings.user_id = users.id
            JOIN books ON borrowings.book_id = books.id
            WHERE borrowings.returned = 0
            ORDER BY borrowings.id
        """)

        borrowings = cursor.fetchall()
        connection.close()
        return borrowings

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def get_borrowing_history() -> Union[list[Row], str]:
    """
    Get the full borrowing history.

    Returns:
        Union[list[Row], str]: A list of borrowing history rows or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                borrowings.id,
                users.name AS user_name,
                books.title AS book_title,
                borrowings.borrow_date,
                borrowings.return_date,
                borrowings.returned
            FROM borrowings
            JOIN users ON borrowings.user_id = users.id
            JOIN books ON borrowings.book_id = books.id
            ORDER BY borrowings.id
        """)

        borrowings = cursor.fetchall()
        connection.close()
        return borrowings

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def add_rating(
    user_id: int,
    book_id: int,
    rating: int,
    review: str | None = None
) -> str:
    """
    Add a rating and optional review for a book.

    Args:
        user_id (int): The ID of the user adding the rating.
        book_id (int): The ID of the rated book.
        rating (int): A rating between 1 and 5.
        review (str | None): Optional written review.

    Returns:
        str: A success or error message.
    """
    try:
        if rating < 1 or rating > 5:
            return "Error: Rating must be between 1 and 5."

        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id FROM users WHERE id = ?",
            (user_id,)
        )
        user = cursor.fetchone()

        if user is None:
            connection.close()
            return "Error: User not found."

        cursor.execute(
            "SELECT id FROM books WHERE id = ?",
            (book_id,)
        )
        book = cursor.fetchone()

        if book is None:
            connection.close()
            return "Error: Book not found."

        cursor.execute(
            """
            INSERT INTO ratings (user_id, book_id, rating, review)
            VALUES (?, ?, ?, ?)
            """,
            (user_id, book_id, rating, review)
        )

        connection.commit()
        connection.close()
        return "Rating added successfully."

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def get_average_rating(book_id: int) -> Union[float, str]:
    """
    Get the average rating for a specific book.

    Args:
        book_id (int): The ID of the book.

    Returns:
        Union[float, str]: The average rating, a message if there are no ratings, or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            """
            SELECT AVG(rating) AS average_rating
            FROM ratings
            WHERE book_id = ?
            """,
            (book_id,)
        )

        result = cursor.fetchone()
        connection.close()

        if result["average_rating"] is None:
            return "No ratings yet."

        return round(result["average_rating"], 2)

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def get_top_rated_books() -> Union[list[Row], str]:
    """
    Get books ordered by their average rating.

    Returns:
        Union[list[Row], str]: A list of top-rated book rows or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                books.id,
                books.title,
                books.author,
                AVG(ratings.rating) AS average_rating
            FROM books
            JOIN ratings ON books.id = ratings.book_id
            GROUP BY books.id
            ORDER BY average_rating DESC
        """)

        books = cursor.fetchall()
        connection.close()
        return books

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def get_most_borrowed_books() -> Union[list[Row], str]:
    """
    Get books ordered by how many times they were borrowed.

    Returns:
        Union[list[Row], str]: A list of most borrowed book rows or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                books.id,
                books.title,
                books.author,
                COUNT(borrowings.id) AS borrow_count
            FROM books
            JOIN borrowings ON books.id = borrowings.book_id
            GROUP BY books.id
            ORDER BY borrow_count DESC
        """)

        books = cursor.fetchall()
        connection.close()
        return books

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def get_total_books() -> Union[int, str]:
    """
    Get the total number of books in the database.

    Returns:
        Union[int, str]: The total number of books or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) AS total FROM books")
        result = cursor.fetchone()

        connection.close()
        return result["total"]

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def get_total_users() -> Union[int, str]:
    """
    Get the total number of users in the database.

    Returns:
        Union[int, str]: The total number of users or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) AS total FROM users")
        result = cursor.fetchone()

        connection.close()
        return result["total"]

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def get_total_borrowed_books() -> Union[int, str]:
    """
    Get the total number of books that are currently borrowed.

    Returns:
        Union[int, str]: The total number of borrowed books or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) AS total FROM books WHERE available = 0")
        result = cursor.fetchone()

        connection.close()
        return result["total"]

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def book_exists(title: str, author: str) -> bool:
    """
    Check if a book already exists in the database.

    Args:
        title (str): The book title.
        author (str): The book author.

    Returns:
        bool: True if the book exists, otherwise False.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id FROM books WHERE title = ? AND author = ?",
            (title, author)
        )

        book = cursor.fetchone()
        connection.close()

        return book is not None

    except sqlite3.Error:
        return False


def add_sample_data() -> str:
    """
    Add sample categories, genres, users, and books to the database.

    Existing categories, genres, and users are protected by UNIQUE constraints.
    Sample books are checked manually before being inserted to avoid duplicates.

    Returns:
        str: A success message.
    """
    add_category("Fiction")
    add_category("Non-fiction")
    add_category("Children")
    add_category("Education")

    add_genre("Fantasy")
    add_genre("Romance")
    add_genre("Mystery")
    add_genre("Science Fiction")
    add_genre("Adventure")

    add_user("Alice Johnson", "alice@email.com")
    add_user("John Smith", "john@email.com")
    add_user("Emma Brown", "emma@email.com")

    sample_books = [
        (
            "The Hobbit",
            "J.R.R. Tolkien",
            1,
            1,
            1937,
            None,
            "A fantasy adventure about Bilbo Baggins."
        ),
        (
            "Pride and Prejudice",
            "Jane Austen",
            1,
            2,
            1813,
            None,
            "A classic romance novel."
        ),
        (
            "Harry Potter and the Philosopher's Stone",
            "J.K. Rowling",
            1,
            1,
            1997,
            None,
            "A young wizard discovers his magical destiny."
        ),
        (
            "The Little Prince",
            "Antoine de Saint-Exupéry",
            3,
            5,
            1943,
            None,
            "A poetic story about childhood, friendship and imagination."
        )
    ]

    for book in sample_books:
        title = book[0]
        author = book[1]

        if not book_exists(title, author):
            add_book(*book)

    return "Sample data added successfully."


def get_books_count_by_category() -> Union[list[Row], str]:
    """
    Get the number of books grouped by category.

    Returns:
        Union[list[Row], str]: A list of rows with category names and book counts,
        or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                categories.name AS category_name,
                COUNT(books.id) AS book_count
            FROM categories
            LEFT JOIN books ON books.category_id = categories.id
            GROUP BY categories.id
            ORDER BY book_count DESC
        """)

        result = cursor.fetchall()
        connection.close()
        return result

    except sqlite3.Error as error:
        return f"SQLite error: {error}"


def get_books_count_by_genre() -> Union[list[Row], str]:
    """
    Get the number of books grouped by genre.

    Returns:
        Union[list[Row], str]: A list of rows with genre names and book counts,
        or an error message.
    """
    try:
        connection = get_connection()
        cursor = connection.cursor()

        cursor.execute("""
            SELECT
                genres.name AS genre_name,
                COUNT(books.id) AS book_count
            FROM genres
            LEFT JOIN books ON books.genre_id = genres.id
            GROUP BY genres.id
            ORDER BY book_count DESC
        """)

        result = cursor.fetchall()
        connection.close()
        return result

    except sqlite3.Error as error:
        return f"SQLite error: {error}"