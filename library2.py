import random
from datetime import datetime



# Tworzę klasę Movie, bo film i serial mają wspólne cechy
# (tytuł, rok, gatunek, liczba odtworzeń)
class Movie:
    def __init__(self, title, year, genre):
        self.title = title        # tytuł filmu
        self.year = year          # rok wydania
        self.genre = genre        # gatunek
        self.plays = 0            # liczba odtworzeń (start od 0)

    def play(self):
        # metoda zwiększa liczbę odtworzeń o 1
        self.plays += 1

    def __str__(self):
        # określam jak film ma być wyświetlany jako tekst
        return f"{self.title} ({self.year})"




# Serial dziedziczy po Movie (bo ma te same podstawowe cechy)
# Dodajemy tylko sezon i odcinek
class Series(Movie):
    def __init__(self, title, year, genre, season, episode):
        super().__init__(title, year, genre)  # używam konstruktora klasy bazowej
        self.season = season                  # numer sezonu
        self.episode = episode                # numer odcinka

    def __str__(self):
        # nadpisuję metodę z Movie (override)
        # żeby serial miał inny format wyświetlania
        return f"{self.title} S{self.season:02d}E{self.episode:02d}"




# Jedna lista na wszystko (filmy i seriale razem)
library = []



def add_movie(title, year, genre):
    # dodaje film do biblioteki
    library.append(Movie(title, year, genre))


def add_series(title, year, genre, season, episode):
    # dodaje jeden odcinek serialu
    library.append(Series(title, year, genre, season, episode))


# Zadanie dodatkowe:
# funkcja dodająca cały sezon serialu (wiele odcinków)
def add_season(title, year, genre, season, episodes_count):
    # pętla tworzy kolejne odcinki
    for episode in range(1, episodes_count + 1):
        add_series(title, year, genre, season, episode)



# FUNKCJE OPERUJĄCE NA DANYCH


def get_movies():
    # filtruję tylko filmy (bez seriali)
    movies = [x for x in library if isinstance(x, Movie) and not isinstance(x, Series)]
    
    # sortuję alfabetycznie po tytule
    return sorted(movies, key=lambda x: x.title)


def get_series():
    # filtruję tylko seriale
    series = [x for x in library if isinstance(x, Series)]
    
    return sorted(series, key=lambda x: x.title)


def search(title):
    # wyszukiwanie po tytule (ignoruje wielkość liter)
    for item in library:
        if item.title.lower() == title.lower():
            return item
    return None


def generate_views():
    # losuję element z biblioteki
    item = random.choice(library)
    
    # losuję liczbę odtworzeń 1–100
    views = random.randint(1, 100)
    
    # dodaję odtworzenia
    item.plays += views


def generate_views_10_times():
    # uruchamiam generate_views 10 razy
    for _ in range(100):
        generate_views()


def top_titles(n, content_type=None):    #argument content_type, jest opcjonalny (w senie jak go nie podam przy wywolywaniu funcji to będzie None) i służy do określenia czy chcę tylko filmy, tylko seriale czy wszystko
    # wybór typu treści
    if content_type == "movie":
        filtered = get_movies()
    elif content_type == "series":
        filtered = get_series()
    else:
        filtered = library

    # sortowanie malejąco po liczbie odtworzeń
    sorted_list = sorted(filtered, key=lambda x: x.plays, reverse=True)

    # zwracam top N
    return sorted_list[:n]


# ==============================
# FUNKCJA LICZĄCA ODCINKI
# ==============================

def count_episodes(title):
    # liczy ile odcinków danego serialu jest w bibliotece
    count = 0
    for item in library:
        if isinstance(item, Series) and item.title.lower() == title.lower():
            count += 1
    return count



# GŁÓWNY PROGRAM
# ==============================

print("Biblioteka filmów")

# dodaję dane
add_movie("Pulp Fiction", 1994, "Crime")
add_movie("Inception", 2010, "Sci-Fi")
add_movie("The Matrix", 1999, "Sci-Fi")
add_movie("The Godfather", 1972, "Crime")

add_season("The Simpsons", 1989, "Animation", 1, 5)
add_season("Breaking Bad", 2008, "Drama", 1, 3)
add_season("Stranger Things", 2016, "Sci-Fi", 1, 4)
add_season("Game of Thrones", 2011, "Fantasy", 1, 6)

# generuję odtworzenia
generate_views_10_times()

# aktualna data
today = datetime.now().strftime("%d.%m.%Y")             #(to NIE jest string, tylko obiekt daty).strftime() zamień tę datę na tekst według wzoru”

print(f"\nNajpopularniejsze filmy i seriale dnia {today}:\n")

# top 3
top = top_titles(3)                                                 #czyki jakbym tutaj dodal 3,"movie" to by mi wyswietlilo tylko filmy  

for item in top:
    print(item, "| odtworzenia:", item.plays)


# przykład użycia funkcji dodatkowej
print("\nLiczba odcinków 'The Simpsons':", count_episodes("The Simpsons"))