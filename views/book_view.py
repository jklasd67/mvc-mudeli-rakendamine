"""
VIEW – kuvab kasutajale HTML-i.

Vaade saab kontrollerilt valmis andmed (raamatute nimekirja)
ja paneb need HTML-malli sisse. Vaade ei loe ega muuda andmeid ise.
"""
import os
from html import escape
from string import Template

TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), "templates")


def _load_template(name):
    with open(os.path.join(TEMPLATE_DIR, name), encoding="utf-8") as f:
        return Template(f.read())


class BookView:
    def render_list(self, books, error=""):
        """Tagastab raamatute nimekirja lehe HTML-ina."""
        if books:
            rows = "\n".join(
                f"""<tr>
                    <td>{escape(b.title)}</td>
                    <td>{escape(b.author)}</td>
                    <td>{b.year}</td>
                    <td>
                      <form method="post" action="/delete">
                        <input type="hidden" name="id" value="{b.id}">
                        <button class="delete" type="submit">Kustuta</button>
                      </form>
                    </td>
                </tr>"""
                for b in books
            )
        else:
            rows = '<tr><td colspan="4" class="empty">Nimekiri on tühi.</td></tr>'

        error_html = f'<p class="error">{escape(error)}</p>' if error else ""

        content = _load_template("list.html").substitute(
            rows=rows, count=len(books), error=error_html
        )
        return _load_template("layout.html").substitute(
            title="Raamatute nimekiri", content=content
        )
