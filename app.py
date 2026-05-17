
from sqlite3 import Row
from typing import Union

from flask import Flask, Response, redirect, render_template, request, url_for

from database import create_tables
from logger_config import logger
from services import (
    add_book,
    add_user,
    add_category,
    add_genre,
    add_rating,
    borrow_book,
    return_book,
    update_book,
    delete_book,
    get_all_books,
    get_all_users,
    get_all_categories,
    get_all_genres,
    get_total_books,
    get_total_users,
    get_total_borrowed_books,
    search_books_by_title,
    search_books_by_author,
    get_average_rating,
    get_top_rated_books,
    get_most_borrowed_books,
    get_books_count_by_category,
    get_books_count_by_genre
)


app: Flask = Flask(__name__)


def create_stars(rating: Union[float, str]) -> str:
    """
    Convert a numeric rating into star symbols.

    If the book has no ratings yet, the function returns a text message.

    Args:
        rating (Union[float, str]): The average rating or a message.

    Returns:
        str: A string with star symbols or a no-rating message.
    """
    if isinstance(rating, str):
        return "No ratings yet"

    rounded_rating = round(rating)
    full_stars = "★" * rounded_rating
    empty_stars = "☆" * (5 - rounded_rating)

    return full_stars + empty_stars


def sort_books(
    books: Union[list[Row], str],
    sort_by: Union[str, None],
    book_ratings: dict[int, dict[str, Union[float, str]]]
) -> Union[list[Row], str]:
    """
    Sort books by title, author, year, or rating.

    Args:
        books (Union[list[Row], str]): The list of books or an error message.
        sort_by (Union[str, None]): The selected sorting option.
        book_ratings (dict[int, dict[str, Union[float, str]]]): Ratings mapped by book ID.

    Returns:
        Union[list[Row], str]: The sorted book list or an error message.
    """
    if isinstance(books, str):
        return books

    if sort_by == "title":
        return sorted(books, key=lambda book: book["title"].lower())

    if sort_by == "author":
        return sorted(books, key=lambda book: book["author"].lower())

    if sort_by == "year":
        return sorted(
            books,
            key=lambda book: book["year"] if book["year"] is not None else 0,
            reverse=True
        )

    if sort_by == "rating":
        return sorted(
            books,
            key=lambda book: (
                book_ratings[book["id"]]["average"]
                if not isinstance(book_ratings[book["id"]]["average"], str)
                else 0
            ),
            reverse=True
        )

    return books


@app.route("/")
def home() -> str:
    """
    Display the home page of the Flask web application.

    The page shows books, users, categories, genres, statistics, reports,
    ratings, search results, and sorted books.

    Returns:
        str: The rendered HTML page.
    """
    create_tables()
    logger.info("Home page opened.")

    search_type = request.args.get("search_type")
    search_text = request.args.get("search_text")
    sort_by = request.args.get("sort_by")

    if search_type == "title" and search_text:
        books = search_books_by_title(search_text)
        logger.info(f"Books searched by title: {search_text}")
    elif search_type == "author" and search_text:
        books = search_books_by_author(search_text)
        logger.info(f"Books searched by author: {search_text}")
    else:
        books = get_all_books()

    users = get_all_users()
    categories = get_all_categories()
    genres = get_all_genres()

    top_rated_books = get_top_rated_books()
    most_borrowed_books = get_most_borrowed_books()
    books_by_category = get_books_count_by_category()
    books_by_genre = get_books_count_by_genre()

    book_ratings: dict[int, dict[str, Union[float, str]]] = {}

    if not isinstance(books, str):
        for book in books:
            average_rating = get_average_rating(book["id"])

            book_ratings[book["id"]] = {
                "average": average_rating,
                "stars": create_stars(average_rating)
            }

    books = sort_books(books, sort_by, book_ratings)

    if sort_by:
        logger.info(f"Books sorted by: {sort_by}")

    top_rated_data: list[dict[str, Union[int, str, float]]] = []

    if not isinstance(top_rated_books, str):
        for book in top_rated_books:
            average_rating = round(book["average_rating"], 2)

            top_rated_data.append({
                "id": book["id"],
                "title": book["title"],
                "author": book["author"],
                "average": average_rating,
                "stars": create_stars(average_rating)
            })

    total_books = get_total_books()
    total_users = get_total_users()
    borrowed_books = get_total_borrowed_books()

    return render_template(
        "index.html",
        books=books,
        users=users,
        categories=categories,
        genres=genres,
        total_books=total_books,
        total_users=total_users,
        borrowed_books=borrowed_books,
        search_type=search_type,
        search_text=search_text,
        sort_by=sort_by,
        book_ratings=book_ratings,
        top_rated_books=top_rated_data,
        most_borrowed_books=most_borrowed_books,
        books_by_category=books_by_category,
        books_by_genre=books_by_genre
    )


@app.route("/add-book", methods=["POST"])
def add_book_route() -> Response:
    """
    Add a new book using data submitted from the Flask form.

    Returns:
        Response: A redirect response back to the home page.
    """
    title = request.form.get("title")
    author = request.form.get("author")
    category_id = request.form.get("category_id")
    genre_id = request.form.get("genre_id")
    year = request.form.get("year")
    image_filename = request.form.get("image_path")
    description = request.form.get("description")

    if not title or not author or not category_id or not genre_id:
        logger.warning("Failed to add book: missing required fields.")
        return redirect(url_for("home"))

    try:
        category_id_int = int(category_id)
        genre_id_int = int(genre_id)
        year_int = int(year) if year else None
    except ValueError:
        logger.warning("Failed to add book: invalid numeric input.")
        return redirect(url_for("home"))

    image_path = f"images/{image_filename}" if image_filename else None

    add_book(
        title,
        author,
        category_id_int,
        genre_id_int,
        year_int,
        image_path,
        description
    )

    logger.info(f"Book added: {title} by {author}")
    return redirect(url_for("home"))


@app.route("/update-book", methods=["POST"])
def update_book_route() -> Response:
    """
    Update an existing book using data submitted from the Flask form.

    Returns:
        Response: A redirect response back to the home page.
    """
    book_id = request.form.get("book_id")
    title = request.form.get("title")
    author = request.form.get("author")
    category_id = request.form.get("category_id")
    genre_id = request.form.get("genre_id")
    year = request.form.get("year")
    image_filename = request.form.get("image_path")
    description = request.form.get("description")

    if not book_id or not title or not author or not category_id or not genre_id:
        logger.warning("Failed to update book: missing required fields.")
        return redirect(url_for("home"))

    try:
        book_id_int = int(book_id)
        category_id_int = int(category_id)
        genre_id_int = int(genre_id)
        year_int = int(year) if year else None
    except ValueError:
        logger.warning("Failed to update book: invalid numeric input.")
        return redirect(url_for("home"))

    image_path = f"images/{image_filename}" if image_filename else None

    update_book(
        book_id_int,
        title,
        author,
        category_id_int,
        genre_id_int,
        year_int,
        image_path,
        description
    )

    logger.info(f"Book updated: ID {book_id_int}")
    return redirect(url_for("home"))


@app.route("/delete-book", methods=["POST"])
def delete_book_route() -> Response:
    """
    Delete a book using its ID.

    Returns:
        Response: A redirect response back to the home page.
    """
    book_id = request.form.get("book_id")

    if not book_id:
        logger.warning("Failed to delete book: missing book ID.")
        return redirect(url_for("home"))

    try:
        book_id_int = int(book_id)
    except ValueError:
        logger.warning("Failed to delete book: invalid book ID.")
        return redirect(url_for("home"))

    delete_book(book_id_int)

    logger.info(f"Book deleted: ID {book_id_int}")
    return redirect(url_for("home"))


@app.route("/add-user", methods=["POST"])
def add_user_route() -> Response:
    """
    Add a new user using data submitted from the Flask form.

    Returns:
        Response: A redirect response back to the home page.
    """
    name = request.form.get("name")
    email = request.form.get("email")

    if not name or not email:
        logger.warning("Failed to add user: missing name or email.")
        return redirect(url_for("home"))

    add_user(name, email)

    logger.info(f"User added: {name} - {email}")
    return redirect(url_for("home"))


@app.route("/add-category", methods=["POST"])
def add_category_route() -> Response:
    """
    Add a new category using data submitted from the Flask form.

    Returns:
        Response: A redirect response back to the home page.
    """
    name = request.form.get("name")

    if not name:
        logger.warning("Failed to add category: missing name.")
        return redirect(url_for("home"))

    add_category(name)

    logger.info(f"Category added: {name}")
    return redirect(url_for("home"))


@app.route("/add-genre", methods=["POST"])
def add_genre_route() -> Response:
    """
    Add a new genre using data submitted from the Flask form.

    Returns:
        Response: A redirect response back to the home page.
    """
    name = request.form.get("name")

    if not name:
        logger.warning("Failed to add genre: missing name.")
        return redirect(url_for("home"))

    add_genre(name)

    logger.info(f"Genre added: {name}")
    return redirect(url_for("home"))


@app.route("/borrow-book", methods=["POST"])
def borrow_book_route() -> Response:
    """
    Borrow a book for a specific user.

    Returns:
        Response: A redirect response back to the home page.
    """
    user_id = request.form.get("user_id")
    book_id = request.form.get("book_id")

    if not user_id or not book_id:
        logger.warning("Failed to borrow book: missing user ID or book ID.")
        return redirect(url_for("home"))

    try:
        user_id_int = int(user_id)
        book_id_int = int(book_id)
    except ValueError:
        logger.warning("Failed to borrow book: invalid numeric input.")
        return redirect(url_for("home"))

    borrow_book(user_id_int, book_id_int)

    logger.info(f"Book borrowed: book ID {book_id_int} by user ID {user_id_int}")
    return redirect(url_for("home"))


@app.route("/return-book", methods=["POST"])
def return_book_route() -> Response:
    """
    Return a borrowed book using its book ID.

    Returns:
        Response: A redirect response back to the home page.
    """
    book_id = request.form.get("book_id")

    if not book_id:
        logger.warning("Failed to return book: missing book ID.")
        return redirect(url_for("home"))

    try:
        book_id_int = int(book_id)
    except ValueError:
        logger.warning("Failed to return book: invalid book ID.")
        return redirect(url_for("home"))

    return_book(book_id_int)

    logger.info(f"Book returned: ID {book_id_int}")
    return redirect(url_for("home"))


@app.route("/add-rating", methods=["POST"])
def add_rating_route() -> Response:
    """
    Add a rating and optional review for a book.

    Returns:
        Response: A redirect response back to the home page.
    """
    user_id = request.form.get("user_id")
    book_id = request.form.get("book_id")
    rating = request.form.get("rating")
    review = request.form.get("review")

    if not user_id or not book_id or not rating:
        logger.warning("Failed to add rating: missing required fields.")
        return redirect(url_for("home"))

    try:
        user_id_int = int(user_id)
        book_id_int = int(book_id)
        rating_int = int(rating)
    except ValueError:
        logger.warning("Failed to add rating: invalid numeric input.")
        return redirect(url_for("home"))

    add_rating(user_id_int, book_id_int, rating_int, review)

    logger.info(
        f"Rating added: book ID {book_id_int}, "
        f"user ID {user_id_int}, rating {rating_int}"
    )
    return redirect(url_for("home"))


if __name__ == "__main__":
    logger.info("Flask application started.")
    print("\nOpen the Flask app here:")
    print("http://127.0.0.1:5000/\n")
    app.run(debug=True)