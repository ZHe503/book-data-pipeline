import requests
import csv
import sys


book = input("Whats the title of the book")

r = requests.get(
    "https://openlibrary.org/search.json",
    params={"q": book},
    timeout=10,
)

r.raise_for_status()

data = r.json()

books = data["docs"]

if not books:
    print(f"No books found for {book} ")
    sys.exit()

books_data = []

for i in books[:5]:  # Limit to first 5 books
    book = books[i]

    title = book.get("title", "Unknown")

    authors = book.get("author_name")
    if authors:
        author = authors[0]
    else:
        author = "Unknown"

    year = book.get("first_publish_year", "Unknown")

    book_data = {
        "title": title,
        "author": author,
        "year": year
    }

    books_data.append(book_data)

print(books_data)


with open("books.csv", "w", newline="") as file:
    fieldnames = ["title", "author", "year"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(books_data)