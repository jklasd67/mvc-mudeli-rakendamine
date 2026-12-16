"""
CONTROLLER – vahendab mudeli ja vaate vahel.

Kontroller saab kasutaja päringu (nt "näita nimekirja" või "lisa raamat"),
küsib/muudab andmeid mudeli kaudu ja annab tulemuse vaatele kuvamiseks.
Iga meetod tagastab (staatus, päised, sisu).
"""


class BookController:
    def __init__(self, model, view):
        self.model = model
        self.view = view

    def index(self, error=""):
        """GET / – näitab raamatute nimekirja."""
        books = self.model.get_all()
        html = self.view.render_list(books, error)
        return "200 OK", [("Content-Type", "text/html; charset=utf-8")], html

    def add(self, form):
        """POST /add – lisab uue raamatu ja suunab tagasi nimekirja."""
        try:
            self.model.add(form.get("title", ""), form.get("author", ""), form.get("year", ""))
        except ValueError as e:
            return self.index(error=str(e))
        return self._redirect("/")

    def delete(self, form):
        """POST /delete – kustutab raamatu ja suunab tagasi nimekirja."""
        try:
            self.model.delete(int(form.get("id", "")))
        except ValueError:
            pass
        return self._redirect("/")

    @staticmethod
    def _redirect(location):
        return "303 See Other", [("Location", location)], ""
