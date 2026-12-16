"""
MODEL – tegeleb ainult andmetega.

Mudel teab, kuidas raamatuid lugeda, lisada ja kustutada.
Ta ei tea midagi HTML-ist ega HTTP-päringutest.
Andmed hoitakse failis data/books.json.
"""
import json
import os
from dataclasses import dataclass, asdict


@dataclass
class Book:
    id: int
    title: str
    author: str
    year: int


class BookModel:
    def __init__(self, data_file):
        self.data_file = data_file
        if not os.path.exists(self.data_file):
            self._save([])

    # --- privaatsed abimeetodid faili lugemiseks/kirjutamiseks ---
    def _load(self):
        with open(self.data_file, encoding="utf-8") as f:
            return [Book(**item) for item in json.load(f)]

    def _save(self, books):
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump([asdict(b) for b in books], f, ensure_ascii=False, indent=2)

    # --- avalikud meetodid, mida kontroller kasutab ---
    def get_all(self):
        """Tagastab kõik raamatud pealkirja järgi sorteerituna."""
        return sorted(self._load(), key=lambda b: b.title.lower())

    def add(self, title, author, year):
        """Lisab uue raamatu. Tõstab ValueError'i, kui andmed on vigased."""
        title, author = title.strip(), author.strip()
        if not title or not author:
            raise ValueError("Pealkiri ja autor on kohustuslikud.")
        try:
            year = int(year)
        except (TypeError, ValueError):
            raise ValueError("Aasta peab olema number.")

        books = self._load()
        new_id = max((b.id for b in books), default=0) + 1
        book = Book(id=new_id, title=title, author=author, year=year)
        books.append(book)
        self._save(books)
        return book

    def delete(self, book_id):
        """Kustutab raamatu id järgi."""
        books = [b for b in self._load() if b.id != book_id]
        self._save(books)
