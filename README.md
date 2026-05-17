# Library Management System - Flask Web Application

## Project Description

Library Management System is a beginner-friendly Python web application created for managing a small library database.

The project is built with Flask and uses SQLite for data storage. It allows the user to manage books, users, categories, genres, borrowings, returns, ratings, reviews, book cover images, searching, sorting, reports, and basic library statistics.

This project was created as a final Python course project and demonstrates how a Flask web interface can be connected to a database using organized Python modules.

---

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Jinja templates
- Object-Oriented Programming concepts
- Type hints
- Docstrings
- Logging
- Basic error handling with try/except

---

## Versions / Requirements

The project was created and tested with:

- Python 3.x
- Flask 3.x
- SQLite
- DB Browser for SQLite
- Visual Studio Code or PyCharm

The project can run on:

- Windows
- macOS
- Linux

Python must be installed before running the project. Flask must also be installed.

---

## Download Links

Python:

https://www.python.org/downloads/

Visual Studio Code:

https://code.visualstudio.com/download

DB Browser for SQLite:

https://sqlitebrowser.org/dl/

Git:

https://git-scm.com/downloads

Flask installation command:

```bash
pip install Flask
```

Or install from `requirements.txt`:

```bash
pip install -r requirements.txt
```

---

## Main Features

### Book Management

- Add books
- Update books
- Delete books
- Show all books
- Add book cover images
- Search books by title
- Search books by author
- Sort books by title
- Sort books by author
- Sort books by year
- Sort books by rating

### User Management

- Add users
- Show all users

### Category and Genre Management

- Add categories
- Add genres
- Show all categories
- Show all genres

### Borrowing System

- Borrow books
- Return books
- Track active borrowed books
- Track borrowing history in the database

### Ratings and Reviews

- Add ratings from 1 to 5
- Add optional reviews
- Display average ratings
- Display ratings with star symbols
- Show top-rated books

### Reports

The Flask web application includes a Reports section with:

- Top-rated books
- Most borrowed books
- Number of books by category
- Number of books by genre
- Total number of books
- Total number of users
- Total number of borrowed books

### Logging

The project uses logging to record important actions.

The log file is created automatically as:

```text
library_app.log
```

The application logs actions such as:

- opening the home page
- adding books
- updating books
- deleting books
- adding users
- adding categories
- adding genres
- borrowing books
- returning books
- adding ratings
- searching books
- sorting books

---

## Project Structure

```text
library_project/
│
├── app.py
├── config.py
├── database.py
├── logger_config.py
├── models.py
├── services.py
├── README.md
├── requirements.txt
├── library.db
├── library_app.log
│
├── sql/
│   └── schema.sql
│
├── templates/
│   └── index.html
│
└── static/
    ├── style.css
    └── images/
        ├── default.jfif
        ├── hobbit.jfif
        ├── dracula.jfif
        └── other_book_images.jfif
```

---

## File Description

### app.py

This is the main Flask file.

It creates the Flask application, defines the web routes, receives data from HTML forms, calls the service functions, sends data to the template, and starts the local web server.

Main responsibilities:

- create the Flask app
- define routes such as `/`, `/add-book`, `/update-book`, `/delete-book`, `/add-user`, `/add-category`, `/add-genre`, `/borrow-book`, `/return-book`, and `/add-rating`
- receive form data using `request.form`
- receive search and sort data using `request.args`
- redirect users after form submission
- render `index.html`
- display ratings with stars
- log important actions

Run the Flask application with:

```bash
python app.py
```

---

### config.py

This file stores the main project paths.

It defines:

- the base directory of the project
- the database path
- the SQL folder path
- the schema file path

The purpose of this file is to avoid repeating the same file paths in multiple places.

---

### database.py

This file handles the SQLite database connection.

Main functions:

- `get_connection()`
- `create_tables()`

`get_connection()` creates and returns a connection to `library.db`.

It also uses:

```python
connection.row_factory = sqlite3.Row
```

This allows database rows to be accessed by column name, for example:

```python
book["title"]
book["author"]
book["available"]
```

instead of numeric indexes like:

```python
book[1]
```

`create_tables()` reads the SQL commands from `sql/schema.sql` and creates the database tables if they do not already exist.

---

### logger_config.py

This file configures the logging system.

It creates log messages in:

```text
library_app.log
```

The logger records important actions from the Flask application, such as adding books, deleting books, borrowing books, returning books, adding users, adding categories, adding genres, and opening the home page.

---

### models.py

This file contains object-oriented classes that represent the main entities of the project.

Classes included:

- `Category`
- `Genre`
- `User`
- `Book`
- `Borrowing`
- `Rating`

These classes model the structure of the project entities and demonstrate Object-Oriented Programming concepts such as:

- classes
- objects
- constructors
- attributes
- `__str__` methods
- type hints
- docstrings

The current Flask implementation works mainly with SQLite rows returned from the database, but `models.py` is kept as an OOP representation of the main entities and can be used for future extensions.

---

### services.py

This file contains the main application logic.

It is the most important file for database operations.

It includes functions for:

- adding categories
- adding genres
- adding users
- adding books
- updating books
- deleting books
- borrowing books
- returning books
- adding ratings and reviews
- searching books by title
- searching books by author
- getting all books
- getting all users
- getting all categories
- getting all genres
- generating reports
- calculating statistics

The Flask routes from `app.py` call the functions from `services.py`.

This separation keeps the project organized:

- `app.py` handles the web routes
- `services.py` handles the application logic
- `database.py` handles the database connection
- `templates/index.html` handles the web page structure
- `static/style.css` handles the design

---

### templates/index.html

This is the main HTML template for the Flask web application.

It uses Jinja syntax to display dynamic data from Python.

Examples of Jinja variables used in the template:

```html
{{ total_books }} {{ total_users }} {{ borrowed_books }} {{ book["title"] }} {{
book["author"] }}
```

The page contains:

- statistics cards
- forms for adding, updating and deleting books
- forms for users, categories and genres
- borrow and return forms
- rating and review form
- search and sort form
- books list
- book cover images
- users list
- categories list
- genres list
- reports section

---

### static/style.css

This file contains the CSS design for the Flask web application.

It styles:

- the main page layout
- cards
- forms
- buttons
- statistics
- book list
- book cover images
- reports
- ratings with stars
- responsive layout for smaller screens

---

### static/images/

This folder contains book cover images used by the Flask application.

In the database, the image path is stored in the `image_path` column.

Example:

```text
images/hobbit.jfif
```

In the HTML template, images are loaded using Flask's `url_for()`:

```html
{{ url_for('static', filename=book['image_path']) }}
```

If a book does not have an image, the application displays:

```text
images/default.jfif
```

Supported image formats:

- jpg
- jpeg
- png
- jfif

Recommended image size:

- 600 x 900 px
- 800 x 1200 px

Important:

The image name written in the database must match the file name from `static/images`.

Example:

If the image file is:

```text
static/images/hobbit.jfif
```

then the value stored in the database should be:

```text
images/hobbit.jfif
```

---

### sql/schema.sql

This file contains the SQL commands used to create the database tables.

The tables are created with:

```sql
CREATE TABLE IF NOT EXISTS
```

This means the tables are created only if they do not already exist.

The database structure is not recreated every time the application runs, so existing data is preserved.

---

### requirements.txt

This file contains the external Python packages needed by the project.

Current dependency:

```text
Flask==3.1.3
```

Install the dependencies with:

```bash
pip install -r requirements.txt
```

---

## Database

The project uses SQLite.

The database file is:

```text
library.db
```

The database tables are created from:

```text
sql/schema.sql
```

---

## Database Tables

The project includes the following tables:

- `categories`
- `genres`
- `users`
- `books`
- `borrowings`
- `ratings`

---

## Table Description

### categories

Stores book categories.

Example categories:

- Fiction
- Non-fiction
- Children
- Education

Main fields:

- `id`
- `name`

The `name` field is unique, so the same category cannot be added twice.

---

### genres

Stores book genres.

Example genres:

- Fantasy
- Romance
- Mystery
- Adventure

Main fields:

- `id`
- `name`

The `name` field is unique, so the same genre cannot be added twice.

---

### users

Stores library users.

Main fields:

- `id`
- `name`
- `email`

The `email` field is unique, so the same email cannot be added twice.

---

### books

Stores books from the library.

Main fields:

- `id`
- `title`
- `author`
- `category_id`
- `genre_id`
- `year`
- `image_path`
- `description`
- `available`

The `available` field shows if the book is currently available or borrowed:

- `1` = available
- `0` = borrowed

`category_id` links the book to the `categories` table.

`genre_id` links the book to the `genres` table.

---

### borrowings

Stores borrowing records.

Main fields:

- `id`
- `user_id`
- `book_id`
- `borrow_date`
- `return_date`
- `returned`

The `returned` field shows if the borrowing is still active or completed:

- `0` = active borrowing
- `1` = returned book

`user_id` links the borrowing to the `users` table.

`book_id` links the borrowing to the `books` table.

---

### ratings

Stores book ratings and optional reviews.

Main fields:

- `id`
- `user_id`
- `book_id`
- `rating`
- `review`

The rating must be between 1 and 5.

`user_id` links the rating to the `users` table.

`book_id` links the rating to the `books` table.

---

## How to Run the Flask Web App

### Step 1: Open the project folder

Open the project folder in Visual Studio Code or PyCharm.

---

### Step 2: Install Flask

If Flask is not installed, run:

```bash
pip install Flask
```

Or, if you use `requirements.txt`, run:

```bash
pip install -r requirements.txt
```

---

### Step 3: Run the application

Run:

```bash
python app.py
```

---

### Step 4: Open the application in the browser

Open this address:

```text
http://127.0.0.1:5000/
```

The Flask web application will open.

---

## How the Application Works

### 1. Starting the application

When `python app.py` is executed, the Flask application starts.

The app runs locally at:

```text
http://127.0.0.1:5000/
```

---

### 2. Creating the database tables

When the home page is opened, the application calls:

```python
create_tables()
```

This function reads `schema.sql` and creates the database tables if they do not already exist.

---

### 3. Displaying the home page

The route `/` calls the `home()` function from `app.py`.

This function:

- gets all books
- gets all users
- gets all categories
- gets all genres
- gets statistics
- gets reports
- calculates ratings
- sorts books if needed
- sends all data to `index.html`

---

### 4. Submitting forms

When the user submits a form, Flask receives the data with:

```python
request.form.get()
```

For example, when adding a book, the application reads:

```python
title = request.form.get("title")
author = request.form.get("author")
category_id = request.form.get("category_id")
```

Then it validates the data, converts numeric values with `int()`, and calls the correct function from `services.py`.

---

### 5. Redirecting after actions

After an operation is completed, the application redirects the user back to the home page:

```python
return redirect(url_for("home"))
```

This avoids resubmitting the form if the page is refreshed.

---

## Search and Sort

The web application allows searching books by:

- title
- author

Search uses SQL `LIKE`, so the user can search by part of a title or author name.

The application also allows sorting books by:

- title
- author
- year
- rating

Sorting is handled in `app.py` by the `sort_books()` function.

---

## Ratings with Stars

The function `create_stars()` in `app.py` converts a numeric rating into star symbols.

Example:

```text
4/5 -> ★★★★☆
5/5 -> ★★★★★
```

If a book has no ratings, the application displays:

```text
No ratings yet
```

---

## Reports

The Reports section displays useful information generated from the database.

### Top Rated Books

Uses the average rating of each book.

### Most Borrowed Books

Counts how many times each book was borrowed.

### Books by Category

Counts how many books exist in each category.

### Books by Genre

Counts how many books exist in each genre.

---

## CRUD Operations

The project includes CRUD operations.

CRUD means:

- Create
- Read
- Update
- Delete

Examples in this project:

### Create

- add book
- add user
- add category
- add genre
- add rating
- borrow book

### Read

- show books
- show users
- show categories
- show genres
- search books
- show reports

### Update

- update book
- borrow book, because it changes `available` to `0`
- return book, because it changes `available` to `1` and `returned` to `1`

### Delete

- delete book

---

## Error Handling

The project uses basic error handling with `try/except`.

Examples of handled errors:

- SQLite errors
- duplicate category names
- duplicate genre names
- duplicate user emails
- invalid numeric input
- missing form fields
- missing books or users

The project also uses parameterized SQL queries with `?`, which helps protect the application from SQL injection.

Example:

```python
cursor.execute(
    "SELECT available FROM books WHERE id = ?",
    (book_id,)
)
```

---

## Logging

The project uses the `logging` module.

Logging is configured in `logger_config.py`.

The log file is:

```text
library_app.log
```

Examples of logged actions:

- Flask application started
- home page opened
- book added
- book updated
- book deleted
- user added
- category added
- genre added
- book borrowed
- book returned
- rating added
- search performed
- sort performed

---

## Important Concepts Demonstrated

This project demonstrates:

- Python functions
- Python modules
- project structure
- Flask routes
- HTML forms
- Jinja templates
- CSS styling
- SQLite database connection
- SQL queries
- parameterized queries
- CRUD operations
- search and sort
- reports and statistics
- type hints
- docstrings
- logging
- basic error handling
- OOP concepts through `models.py`

---

## How to Present the Project

A short presentation explanation:

This is a Library Management System built with Python, Flask and SQLite.

The application allows users to manage books, users, categories and genres. It also includes borrowing and returning books, ratings, reviews, searching, sorting and reports.

The project is organized into multiple files. `app.py` contains the Flask routes, `services.py` contains the main application logic, `database.py` handles the SQLite connection, `config.py` stores important paths, `schema.sql` creates the tables, `index.html` contains the Jinja HTML interface, and `style.css` contains the design.

The application uses SQLite for data storage and parameterized SQL queries for safer database operations. It also uses logging to record important actions.

---

## Notes

This project was created as a beginner Python final project.

It focuses on:

- clear project structure
- Flask web development
- database interaction
- CRUD functionality
- readable code
- basic validation
- reports
- presentation-ready organization
