from main import clean_book, process_books, MAX_RESULTS


def test_clean_book_full_record():
    raw = {
        "title": "Dune",
        "author_name": ["Frank Herbert", "Someone Else"],
        "first_publish_year": 1966,
    }

    result = clean_book(raw)

    assert result == {"title": "Dune", "author": "Frank Herbert", "year": 1965}

def test_clean_book_without_author_key():
    raw = {
        "title": "Dune",
        "first_publish_year": 1965
    }

    result = clean_book(raw)

    assert result == {"title": "Dune", "author": "Unknown", "year": 1965}

def test_clean_book_with_empty_author_list():
    raw = {
        "title": "Dune",
        "author_name": [],
        "first_publish_year": 1965
    }

    result = clean_book(raw)

    assert result == {"title": "Dune", "author": "Unknown", "year": 1965 }

def test_clean_book_without_publish_year():
    raw = {
        "title": "Dune",
        "author_name": ["Frank Herbert"]
    }

    result = clean_book(raw)

    assert result == {
        "title": "Dune", "author": "Frank Herbert", "year": "Unknown"}

def test_clean_book_with_empty_dictionary():
    raw = {}

    result = clean_book(raw)

    assert result == {"title": "Unknown", "author": "Unknown", "year": "Unknown"}


def test_process_books_respects_limit():
    raw_books = [
        {"title": f"Book {i}", "author_name": ["Author"], "first_publish_year": 2000}
        for i in range(MAX_RESULTS + 3)
    ]

    result = process_books(raw_books)

    assert [book["title"] for book in result] == [f"Book {i}" for i in range(MAX_RESULTS)]

def test_process_books_with_empty_list():
    raw_books = []

    result = process_books(raw_books)

    assert result == []
