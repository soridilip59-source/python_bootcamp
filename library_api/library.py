
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Library API")


# 1. Book model for creating a book
class BookCreate(BaseModel):
    title: str
    author: str
    available: bool = True


# 2. Existing books
books = [
    {
        "id": 1,
        "title": "Python Basics",
        "author": "John Smith",
        "available": True
    },
    {
        "id": 2,
        "title": "FastAPI Guide",
        "author": "Alex Martin",
        "available": True
    },
    {
        "id": 3,
        "title": "Learning SQL",
        "author": "David Miller",
        "available": False
    }
]


# 3. GET all books with optional available filter
@app.get("/books")
def get_books(available: bool | None = None):

    if available is None:
        return books

    filtered_books = []

    for book in books:
        if book["available"] == available:
            filtered_books.append(book)

    return filtered_books


# 4. GET book statistics
@app.get("/books/stats")
def get_book_stats():

    total_books = len(books)

    available_books = 0

    for book in books:
        if book["available"] is True:
            available_books += 1

    return {
        "total": total_books,
        "available": available_books
    }


# 5. GET book by ID
@app.get("/books/{book_id}")
def get_book(book_id: int):

    for book in books:
        if book["id"] == book_id:
            return book

    raise HTTPException(
        status_code=404,
        detail="Book not found"
    )


# 6. POST create a new book
@app.post("/books")
def create_book(book: BookCreate):

    # Check duplicate title
    for existing_book in books:
        if existing_book["title"].lower() == book.title.lower():
            raise HTTPException(
                status_code=400,
                detail="Book with this title already exists"
            )

    # Generate new ID
    new_id = max(existing_book["id"] for existing_book in books) + 1

    # Convert model to dictionary
    new_book = {
        "id": new_id,
        "title": book.title,
        "author": book.author,
        "available": book.available
    }

    # Add book to list
    books.append(new_book)

    return new_book
