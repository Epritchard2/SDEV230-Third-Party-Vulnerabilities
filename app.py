"""A small personal reading list. Runs offline without starting a server."""

import requests
from flask import Flask
from jinja2 import Environment, select_autoescape

app = Flask(__name__)
templates = Environment(autoescape=select_autoescape(default=True))
books = [
    {"title": "Python Practice", "topic": "Python basics"},
    {"title": "Web Security Notes", "topic": "Dependency security"},
]


@app.route("/")
def reading_list():
    # Prepare search links without sending any network requests.
    items = []
    for book in books:
        search = requests.Request(
            "GET", "https://www.google.com/search", params={"q": book["title"]}
        ).prepare()
        items.append({**book, "url": search.url})
    template = templates.from_string("""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>My Reading List</title></head>
<body><h1>My Reading List</h1><ul>
{% for book in books %}
<li><a href="{{ book.url }}">{{ book.title }}</a> - {{ book.topic }}</li>
{% endfor %}
</ul></body></html>""")
    return template.render(books=items)


if __name__ == "__main__":
    # Flask's test client runs the route in memory; no listening port is opened.
    with app.test_client() as client:
        response = client.get("/")
        html = response.get_data(as_text=True)
        assert response.status_code == 200
        assert "Python Practice" in html
        assert "Web Security Notes" in html
        assert "q=Python+Practice" in html
        assert html.count("<li>") == 2
        assert client.get("/missing").status_code == 404
        print("PASS: reading list, template rendering, search links, and 404 response.")
        print(html)
