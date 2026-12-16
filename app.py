"""
Rakenduse käivitusfail ja marsruutija (router).

Siin luuakse Model, View ja Controller ning seotakse URL-id
kontrolleri meetoditega. Kasutab ainult Pythoni standardteeki,
seega pole vaja midagi installida.

Käivitamine:  python3 app.py   ->  ava http://localhost:8000
"""
import os
from urllib.parse import parse_qs
from wsgiref.simple_server import make_server

from models.book_model import BookModel
from views.book_view import BookView
from controllers.book_controller import BookController

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = BookModel(os.path.join(BASE_DIR, "data", "books.json"))
view = BookView()
controller = BookController(model, view)


def read_form(environ):
    """Loeb POST-päringu vormiandmed sõnastikku."""
    size = int(environ.get("CONTENT_LENGTH") or 0)
    body = environ["wsgi.input"].read(size).decode("utf-8")
    return {key: values[0] for key, values in parse_qs(body).items()}


def serve_static(path):
    file_path = os.path.join(BASE_DIR, "static", os.path.basename(path))
    if not os.path.isfile(file_path):
        return "404 Not Found", [("Content-Type", "text/plain")], "Faili ei leitud"
    with open(file_path, encoding="utf-8") as f:
        return "200 OK", [("Content-Type", "text/css; charset=utf-8")], f.read()


def app(environ, start_response):
    method = environ["REQUEST_METHOD"]
    path = environ["PATH_INFO"]

    if method == "GET" and path == "/":
        status, headers, body = controller.index()
    elif method == "POST" and path == "/add":
        status, headers, body = controller.add(read_form(environ))
    elif method == "POST" and path == "/delete":
        status, headers, body = controller.delete(read_form(environ))
    elif method == "GET" and path.startswith("/static/"):
        status, headers, body = serve_static(path)
    else:
        status, headers, body = "404 Not Found", [("Content-Type", "text/plain; charset=utf-8")], "Lehte ei leitud"

    start_response(status, headers)
    return [body.encode("utf-8")]


if __name__ == "__main__":
    port = 8000
    print(f"Rakendus töötab: http://localhost:{port}  (peatamiseks Ctrl+C)")
    with make_server("", port, app) as server:
        server.serve_forever()
