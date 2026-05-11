# Analiza i Tłumaczenie Tekstu

Aplikacja internetowa stworzona w Streamlit do analizy sentymentu tekstu w języku angielskim oraz tłumaczenia z języka angielskiego na język niemiecki z wykorzystaniem modeli Hugging Face.

## Funkcje

- analiza sentymentu tekstu w języku angielskim - aplikacja rozpoznaje, czy wpisany tekst ma wydźwięk pozytywny czy negatywny
- tłumaczenie tekstu z języka angielskiego na język niemiecki - aplikacja zamienia wpisany tekst po angielsku na jego niemieckie tłumaczenie
- komunikaty o ładowaniu, sukcesie i błędach - użytkownik widzi informacje o tym, kiedy model się ładuje, kiedy operacja zakończyła się poprawnie i kiedy wystąpił problem
- proste efekty wizualne dla wyników sentymentu - dla wyniku pozytywnego pojawiają się balony, a dla negatywnego animowany czerwony znak X

## Wymagania

- Python 3.12

## Instalacja

```powershell
py -m pip install -r requirements.txt
```

## Uruchomienie

```powershell
py -m streamlit run s27540_streamlit_app.py
```

## Przykładowe testy

### Analiza sentymentu

- `I love this app, it is amazing and very helpful.`
- `This is the worst experience I have ever had.`
- `I am disappointed and frustrated.`

### Tłumaczenie

- `I love apples.`
- `My mother is at home.`
- `Artificial intelligence helps students learn faster.`

## Autor

- numer indeksu: `s27540`
