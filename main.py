import requests
import csv
MAX_RESULTS = 5


def fetch_books(query):
    r = requests.get(
        "https://openlibrary.org/search.json",
        params={"q": query},
        timeout=10,
    )

    r.raise_for_status()

    data = r.json()
    books = data.get("docs", [])

    return books

def clean_book(raw_book):
        
    title = raw_book.get("title", "Unknown")

    authors = raw_book.get("author_name")
    if authors:
        author = authors[0]
    else:
        author = "Unknown"

    year = raw_book.get("first_publish_year", "Unknown")

    book_data = {
        "title": title,
        "author": author,
        "year": year
    }

    return book_data


def process_books(books):
    books_data = []

    for book in books[:MAX_RESULTS]:
        book_data = clean_book(book)
        books_data.append(book_data)

    return books_data


def save_books_to_csv(books_data, filename):
    with open(filename, "w", newline="") as file:
        fieldnames = ["title", "author", "year"]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(books_data)


def main():
    query = input("Whats the title of the book: ")

    try:
        books = fetch_books(query)

    except requests.RequestException as e:
        print(f"Error fetching books: {e}")
        return

    if not books:
        print(f"No books found for {query}")
        return

    books_data = process_books(books)

    print(books_data)

    save_books_to_csv(books_data, "output/books.csv")


if __name__ == "__main__":
    main()

    