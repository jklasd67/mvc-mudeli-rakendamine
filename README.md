# Raamatute nimekiri – MVC veebirakendus

Lihtne veebirakendus, mis näitab raamatute nimekirja. Raamatuid saab lisada ja kustutada.
Rakendus on üles ehitatud **MVC (Model–View–Controller)** arhitektuuri järgi.

Kasutab ainult Pythoni standardteeki, seega pole vaja midagi installida.

## Käivitamine

```bash
python3 app.py
```

Ava brauseris: http://localhost:8000

## Failide struktuur

```
raamatud-mvc/
├── app.py                         # käivitus + marsruutija (URL -> kontrolleri meetod)
├── models/
│   └── book_model.py              # MODEL
├── views/
│   ├── book_view.py               # VIEW
│   └── templates/
│       ├── layout.html            # lehe üldine raam
│       └── list.html              # nimekirja ja lisamisvormi mall
├── controllers/
│   └── book_controller.py         # CONTROLLER
├── data/
│   └── books.json                 # andmed (raamatud)
└── static/
    └── style.css                  # kujundus
```

## MVC osad

### Model – `models/book_model.py`
Tegeleb **ainult andmetega**. Klass `Book` kirjeldab ühte raamatut (id, pealkiri, autor, aasta)
ja klass `BookModel` loeb ning salvestab raamatuid faili `data/books.json`.
Meetodid: `get_all()` (kõik raamatud), `add()` (lisa raamat, kontrollib andmete õigsust), `delete()` (kustuta).
Mudel ei tea midagi HTML-ist ega brauserist.

### View – `views/book_view.py` + `views/templates/`
Vastutab **selle eest, mida kasutaja näeb**. Klass `BookView` saab kontrollerilt raamatute nimekirja
ja paneb selle HTML-mallidesse (`layout.html`, `list.html`). Vaade ei loe faili ega muuda andmeid –
ta ainult kuvab talle antud andmeid.

### Controller – `controllers/book_controller.py`
On **vahendaja mudeli ja vaate vahel**. Klass `BookController` võtab vastu kasutaja tegevuse:
- `index()` – küsib mudelilt raamatud ja annab need vaatele kuvamiseks;
- `add()` – annab vormi andmed mudelile salvestamiseks; vea korral näitab veateadet;
- `delete()` – palub mudelil raamatu kustutada.

Pärast lisamist/kustutamist suunab kontroller kasutaja tagasi nimekirja lehele.

## Kuidas päring liigub (näide: raamatu lisamine)

1. Kasutaja täidab vormi ja vajutab **Lisa** → brauser saadab `POST /add`.
2. `app.py` marsruutija suunab päringu meetodile `BookController.add()`.
3. **Controller** kutsub välja `BookModel.add()`.
4. **Model** kontrollib andmed ja salvestab raamatu faili `books.json`.
5. Controller suunab brauseri tagasi lehele `/` → `index()` küsib mudelilt uue nimekirja.
6. **View** teeb nimekirjast HTML-i, mis näidatakse kasutajale.
