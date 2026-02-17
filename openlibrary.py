import requests
import csv

URL:str = "https://openlibrary.org/search.json"

selected_books = []
seen_ids = set()
page = 1

while len(selected_books) < 50:

    params = {
        "q": "subject:fiction AND first_publish_year:[2001 TO *]",
        "limit": 200,
        "page": page
    }

    response = requests.get(URL, params=params)

    if response.status_code != 200:
        print("Request failed:", response.status_code)
        break

    data = response.json()
    books = data.get("docs", [])

    if not books:
        print("No more results available.")
        break

    for book in books:
        year = book.get("first_publish_year")
        work_id = book.get("key")

        if year and year > 2000 and work_id not in seen_ids:

            selected_books.append({
                "title": book.get("title", "N/A"),
                "author": ", ".join(book.get("author_name", [])),
                "year": year
            })

            seen_ids.add(work_id)

            if len(selected_books) == 50:
                break

    page += 1



selected_books.sort(key=lambda x: x["year"])



with open("books.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["title", "author", "year"])
    writer.writeheader()
    writer.writerows(selected_books)


print("Done! 50 books saved to books.csv")
