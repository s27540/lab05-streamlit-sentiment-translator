import streamlit as st
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer, pipeline


st.set_page_config(
    page_title="Analiza i Tłumaczenie Tekstu",
    page_icon=":earth_africa:",
    layout="centered",
)


SENTIMENT_MODEL = "distilbert-base-uncased-finetuned-sst-2-english"
TRANSLATION_MODEL = "Helsinki-NLP/opus-mt-en-de"
INDEX = "s27540"


@st.cache_resource(show_spinner=False)
def load_sentiment_pipeline():
    return pipeline("sentiment-analysis", model=SENTIMENT_MODEL)


@st.cache_resource(show_spinner=False)
def load_translation_pipeline():
    tokenizer = AutoTokenizer.from_pretrained(TRANSLATION_MODEL)
    model = AutoModelForSeq2SeqLM.from_pretrained(TRANSLATION_MODEL)
    return tokenizer, model


def render_header():
    st.markdown(
        """
        <style>
        .hero-title {
            padding: 1.1rem 0 1.25rem 0;
            margin-bottom: 1rem;
            border-bottom: 2px solid rgba(140, 98, 57, 0.18);
        }

        .hero-title h1 {
            margin: 0;
            font-family: "Trebuchet MS", Verdana, sans-serif;
            font-size: 2.5rem;
            line-height: 1.05;
            letter-spacing: 0.01em;
            color: #bcc4cf;
            font-weight: 800;
        }

        .hero-title p {
            margin: 0.45rem 0 0 0;
            font-family: Arial, sans-serif;
            font-size: 1rem;
            color: #4b5563;
            font-weight: 500;
        }
        </style>
        <div class="hero-title">
            <h1>Analiza i Tłumaczenie Tekstu</h1>
            <p>Sentyment tekstu w języku angielskim oraz tłumaczenie z angielskiego na niemiecki</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write(
        "Aplikacja wykorzystuje modele z Hugging Face do analizy emocjonalnego "
        "wydźwięku tekstu oraz do tłumaczenia tekstu z języka angielskiego na niemiecki."
    )
    st.info(
        "Instrukcja: wybierz tryb pracy, wpisz tekst po angielsku i kliknij przycisk, "
        "aby uruchomić odpowiedni model."
    )


def show_negative_overlay():
    st.markdown(
        """
        <style>
        @keyframes negative-shake-fade {
            0% { transform: translate(-50%, -50%) scale(0.65) rotate(0deg); opacity: 0; }
            10% { transform: translate(-50%, -50%) scale(1.00) rotate(-8deg); opacity: 1; }
            20% { transform: translate(-50%, -50%) scale(1.08) rotate(8deg); opacity: 1; }
            35% { transform: translate(-50%, -50%) scale(1.00) rotate(-6deg); opacity: 1; }
            50% { transform: translate(-50%, -50%) scale(1.04) rotate(5deg); opacity: 1; }
            70% { transform: translate(-50%, -50%) scale(0.96) rotate(-3deg); opacity: 0.85; }
            100% { transform: translate(-50%, -50%) scale(0.75) rotate(0deg); opacity: 0; }
        }

        .negative-overlay {
            position: fixed;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            font-size: 9rem;
            font-weight: 900;
            line-height: 1;
            color: #d00000;
            text-shadow: 0 0 26px rgba(208, 0, 0, 0.45);
            z-index: 9999;
            pointer-events: none;
            animation: negative-shake-fade 1.8s ease-in-out forwards;
        }
        </style>
        <div class="negative-overlay">X</div>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar():
    with st.sidebar:
        st.header("Dostępne funkcje")
        st.write("- analiza sentymentu (ENG)")
        st.caption("Sprawdza, czy tekst jest bardziej pozytywny czy negatywny.")
        st.write("- tlumaczenie ENG -> DE")
        st.caption("Tlumaczy wpisany tekst z języka angielskiego na niemiecki.")
        st.caption(
            "Przy pierwszym uruchomieniu model może ładować się dłużej, "
            "ponieważ pliki są pobierane i cache'owane lokalnie."
        )


def sentiment_view():
    st.markdown("### Analiza sentymentu")
    text = st.text_area(
        "Wpisz tekst po angielsku",
        placeholder="I really enjoyed the workshop and learned a lot.",
        height=160,
    )

    if st.button("Analizuj tekst", use_container_width=True):
        if not text.strip():
            st.warning("Najpierw wpisz tekst do analizy.")
            return

        try:
            with st.spinner("Ładowanie modelu i analiza tekstu..."):
                classifier = load_sentiment_pipeline()
                result = classifier(text)[0]

            label = result["label"]
            score = float(result["score"])

            st.success("Analiza zakończona pomyślnie.")
            st.write(f"**Klasyfikacja:** {label}")
            st.write(f"**Pewność modelu:** {score:.2%}")

            if label.upper() == "POSITIVE":
                st.balloons()
            elif label.upper() == "NEGATIVE":
                show_negative_overlay()
        except Exception as exc:
            st.error("Nie udało sie uruchomić analizy sentymentu.")
            st.exception(exc)


def translation_view():
    st.markdown("### Tłumaczenie tekstu")
    text = st.text_area(
        "Wpisz tekst po angielsku",
        placeholder="Artificial intelligence can support people in everyday work.",
        height=160,
        key="translation_input",
    )

    if st.button("Przetłumacz na niemiecki", use_container_width=True):
        if not text.strip():
            st.warning("Najpierw wpisz tekst do przetłumaczenia.")
            return

        try:
            with st.spinner("Ładowanie modelu i tłumaczenie tekstu..."):
                tokenizer, model = load_translation_pipeline()
                encoded = tokenizer(
                    text,
                    return_tensors="pt",
                    truncation=True,
                    max_length=256,
                )
                generated = model.generate(
                    **encoded,
                    max_length=256,
                    num_beams=4,
                    early_stopping=True,
                )
                translated_text = tokenizer.decode(
                    generated[0],
                    skip_special_tokens=True,
                )

            st.success("Tłumaczenie zakończone pomyślnie.")
            st.text_area(
                "Wynik tłumaczenia (DE)",
                value=translated_text,
                height=160,
                disabled=True,
            )
        except Exception as exc:
            st.error("Nie udało sie wykonać tłumaczenia.")
            st.exception(exc)


def main():
    render_header()
    render_sidebar()

    mode = st.selectbox(
        "Wybierz funkcje aplikacji",
        (
            "Analiza sentymentu tekstu (ENG)",
            "Tłumaczenie tekstu z angielskiego na niemiecki",
        ),
    )

    if mode == "Analiza sentymentu tekstu (ENG)":
        sentiment_view()
    else:
        translation_view()

    st.divider()
    st.caption(f"Numer indeksu: {INDEX}")


if __name__ == "__main__":
    main()
