import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import random

# Ustawienia strony Streamlit
st.set_page_config(page_title="Świąteczna Kartka", page_icon="🎄", layout="centered")
st.title("🎄 Generator Świątecznej Kartki z Mikołajem")

# =====================================
# KONTROLKI W PANELU BOCZNYM (STREAMLIT)
# =====================================
st.sidebar.header("Ustawienia sceny")

# 1. Kolor skóry
kolor_skory = st.sidebar.color_picker("Kolor skóry Mikołaja", "#ffcc99")

# 2. Kolor ubrania
kolor_ubrania = st.sidebar.color_picker("Kolor ubrania i czapki", "#FF0000")

# 3. Liczba prezentów
liczba_prezentow = st.sidebar.slider("Liczba prezentów", min_value=0, max_value=8, value=4)

# 4. Liczba choinek
liczba_choinek = st.sidebar.slider("Liczba choinek", min_value=0, max_value=5, value=2)

# Dodatkowa opcja generowania losowego śniegu i gwiazd za każdym razem
if st.sidebar.button("Generuj nowy układ śniegu/gwiazd"):
    st.rerun()

# =====================================
# FUNKCJA RYSUJĄCA ŚNIEG
# =====================================
def rysuj_snieg(ax, liczba):
    random.seed(42)  # Zapewnia stałe pozycje przy zmianie suwaków
    for i in range(liczba):
        x = random.uniform(0, 10)
        y = random.uniform(0, 10)
        rozmiar = random.randint(15, 50)

        if rozmiar > 30:
            kolor = "white"
        else:
            kolor = "lightblue"

        ax.scatter(x, y, s=rozmiar, color=kolor)

# =====================================
# FUNKCJA RYSUJĄCA CHOINKĘ
# =====================================
def rysuj_choinke(ax, x, y):
    # Pień
    ax.add_patch(patches.Rectangle(
        (x - 0.15, y), 0.3, 0.7,
        color="saddlebrown"
    ))

    # Gałęzie
    for i in range(3):
        ax.add_patch(patches.Polygon([
            (x - 0.8 + i * 0.1, y + 0.4 + i * 0.65),
            (x + 0.8 - i * 0.1, y + 0.4 + i * 0.65),
            (x, y + 1.7 + i * 0.65)
        ], color="forestgreen"))

    # Gwiazdka
    ax.scatter(x, y + 2.8, color="gold", marker="*", s=180)

# =====================================
# FUNKCJA RYSUJĄCA MIKOŁAJA
# =====================================
def rysuj_mikolaja(ax, skin_color, cloth_color):
    # Ciemniejszy odcień ubrania na krawędzie
    dark_cloth = "#8b0000" if cloth_color.lower() == "#ff0000" else cloth_color

    # NOGI - dodane pod czerwonym strojem
    ax.add_patch(patches.Rectangle(
        (4.0, 0.7), 0.75, 1.2,
        facecolor="black", edgecolor="black"
    ))

    ax.add_patch(patches.Rectangle(
        (5.25, 0.7), 0.75, 1.2,
        facecolor="black", edgecolor="black"
    ))

    # Białe obszycie butów
    ax.add_patch(patches.Rectangle(
        (3.98, 0.65), 0.8, 0.2, color="white"
    ))

    ax.add_patch(patches.Rectangle(
        (5.23, 0.65), 0.8, 0.2, color="white"
    ))

    # Buty
    ax.add_patch(patches.Ellipse(
        (4.25, 0.55), 1.0, 0.45, color="black"
    ))

    ax.add_patch(patches.Ellipse(
        (5.75, 0.55), 1.0, 0.45, color="black"
    ))

    # CZERWONY STRÓJ (TŁÓW)
    ax.add_patch(patches.Rectangle(
        (3.5, 1.7), 3, 3,
        facecolor=cloth_color, edgecolor=dark_cloth, linewidth=3
    ))

    # Białe obszycie dołu kurtki
    ax.add_patch(patches.Rectangle(
        (3.5, 1.65), 3, 0.2, color="white"
    ))

    # Czarny pasek
    ax.add_patch(patches.Rectangle(
        (3.5, 2.7), 3, 0.35, color="black"
    )) 

    # Złota klamra
    ax.add_patch(patches.Rectangle(
        (4.7, 2.68), 0.6, 0.4,
        facecolor="gold", edgecolor="black"
    ))

    # Guziki
    for y in [3.7, 3.3]:
        ax.add_patch(patches.Circle(
            (5, y), 0.08, color="gold"
        ))

    # RĘCE - elipsy zachodzące na tułów
    # Lewa ręka
    ax.add_patch(patches.Ellipse(
        (3.65, 3.65), 1.0, 1.8,
        angle=25,
        facecolor=cloth_color,
        edgecolor=dark_cloth,
        linewidth=2
    ))

    # Prawa ręka
    ax.add_patch(patches.Ellipse(
        (6.35, 3.65), 1.0, 1.8,
        angle=-25,
        facecolor=cloth_color,
        edgecolor=dark_cloth,
        linewidth=2
    ))

    # Ponowne narysowanie tułowia, aby ręce wyglądały na połączone z kurtką
    ax.add_patch(patches.Rectangle(
        (3.5, 1.7), 3, 3,
        facecolor=cloth_color,
        edgecolor=dark_cloth,
        linewidth=2
    ))

    # Białe mankiety
    ax.add_patch(patches.Ellipse(
        (3.15, 2.85), 0.55, 0.25,
        angle=25, color="white"
    ))

    ax.add_patch(patches.Ellipse(
        (6.85, 2.85), 0.55, 0.25,
        angle=-25, color="white"
    ))

    # Czarne rękawiczki
    ax.add_patch(patches.Circle(
        (3.05, 2.65), 0.28, color="black"
    ))

    ax.add_patch(patches.Circle(
        (6.95, 2.65), 0.28, color="black"
    ))

    # GŁOWA
    ax.add_patch(patches.Circle(
        (5, 5.3), 1.05,
        facecolor=skin_color, edgecolor="black", linewidth=2
    ))

    # BRODA
    ax.add_patch(patches.Polygon([
        (4.0, 5.0),
        (6.0, 5.0),
        (5.9, 4.3),
        (5.6, 3.8),
        (5.0, 3.4),
        (4.4, 3.8),
        (4.1, 4.3)
    ], facecolor="white", edgecolor="lightgray", linewidth=2))

    # Wąsy
    ax.add_patch(patches.Ellipse(
        (4.65, 5.0), 0.65, 0.3, color="white"
    ))

    ax.add_patch(patches.Ellipse(
        (5.35, 5.0), 0.65, 0.3, color="white"
    ))

    # Oczy
    for x in [4.6, 5.4]:
        ax.add_patch(patches.Circle(
            (x, 5.55), 0.08, color="black"
        ))

    # Nos
    ax.add_patch(patches.Circle(
        (5, 5.2), 0.16, color="red"
    ))

    # CZAPKA
    ax.add_patch(patches.Polygon([
        (3.9, 6.0),
        (6.1, 6.0),
        (5.4, 7.6)
    ], facecolor=cloth_color, edgecolor=dark_cloth, linewidth=2))

    # Białe obszycie czapki
    ax.add_patch(patches.Rectangle(
        (3.9, 5.9), 2.2, 0.3, color="white"
    ))

    # Pompon
    ax.add_patch(patches.Circle(
        (5.4, 7.6), 0.25, color="white"
    ))

# =====================================
# FUNKCJA RYSUJĄCA WOREK I PREZENTY
# =====================================
def rysuj_worek(ax, ile_prezentow):
    # Worek stoi na ziemi
    ax.add_patch(patches.Ellipse(
        (7.8, 2.0), 1.8, 2.4,
        facecolor="saddlebrown",
        edgecolor="black", linewidth=2
    ))

    # Związanie worka
    ax.add_patch(patches.Rectangle(
        (7.3, 3.05), 1, 0.25,
        color="gold"
    ))

    # Napis
    ax.text(
        7.8, 1.9, "PREZENTY",
        color="white", fontsize=9,
        fontweight="bold", ha="center",
        rotation=90
    )

    # Kolorowe prezenty u podstawy worka
    kolory = ["yellow", "blue", "pink", "lime", "orange", "cyan", "magenta", "purple"]

    for i in range(ile_prezentow):
        x = 7.0 + (i % 2) * 0.6
        y = 0.15 + (i // 2) * 0.5

        ax.add_patch(patches.Rectangle(
            (x, y), 0.5, 0.5,
            facecolor=kolory[i % len(kolory)],
            edgecolor="white", linewidth=2
        ))

        # Wstążka
        ax.plot(
            [x + 0.25, x + 0.25],
            [y, y + 0.5],
            color="red", linewidth=2
        )

# =====================================
# GŁÓWNA CZĘŚĆ GENEROWANIA KARTKI
# =====================================
fig, ax = plt.subplots(figsize=(10, 10))

# Granatowe świąteczne tło
ax.set_facecolor("#142b4a")
fig.patch.set_facecolor("#142b4a")

# Śnieżna ziemia
ax.add_patch(patches.Rectangle(
    (0, 0), 10, 0.4,
    color="white"
))

# Śnieg na niebie
rysuj_snieg(ax, 120)

# Automatyczne pozycjonowanie zadanej liczby choinek
if liczba_choinek > 0:
    pozycje_choinek = [1.2, 9.0, 2.5, 7.5, 5.0]  # Szablon ciekawych pozycji
    for i in range(min(liczba_choinek, len(pozycje_choinek))):
        # Jeśli chcemy narysować środkową (5.0), upewniamy się, że nie zasłoni Mikołaja bezpośrednio (może być nieco przesunięta)
        pos_x = pozycje_choinek[i]
        if pos_x == 5.0:
            pos_y = 0.4
            rysuj_choinke(ax, pos_x, pos_y)
        else:
            rysuj_choinke(ax, pos_x, 0.4)

# Rysowanie Mikołaja ze zmiennymi parametrami
rysuj_mikolaja(ax, skin_color=kolor_skory, cloth_color=kolor_ubrania)

# Rysowanie worka i wybranej liczby prezentów
rysuj_worek(ax, liczba_prezentow)

# Gwiazdki na niebie
random.seed(99)  # Stały układ gwiazdek przy zmianach parametrów
for i in range(20):
    x = random.uniform(0, 10)
    y = random.uniform(7.5, 10)

    if i % 2 == 0:
        ax.scatter(x, y, color="gold", marker="*", s=90)
    else:
        ax.scatter(x, y, color="white", marker="*", s=60)

# Napis świąteczny
ax.text(
    5, 9.3, "WESOŁYCH ŚWIĄT!",
    fontsize=23,
    color="gold",
    fontweight="bold",
    ha="center"
)

# Ustawienia rysunku
ax.set_xlim(0, 10)
ax.set_ylim(0, 10)
ax.set_aspect("equal")
ax.axis("off")

# Wyświetlenie obrazka w Streamlit
st.pyplot(fig)
