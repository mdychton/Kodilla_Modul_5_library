import random

# Tworzę klasę bazową Movie
# Dlaczego? Bo film i serial mają wspólne cechy (tytuł, rok, gatunek, liczba odtworzeń)
class Movie:
    def __init__(self, title, year, genre):
        # Przypisuję podstawowe atrybuty
        self.title = title
        self.year = year
        self.genre = genre
        self.plays = 0  # Na start liczba odtworzeń = 0

    def play(self):
        # Metoda zwiększa liczbę odtworzeń o 1
        self.plays += 1

    def __str__(self):
        # Definiuję jak obiekt ma być wyświetlany jako string
        return f"{self.title} ({self.year})"


# Tworzę klasę Series, która DZIEDZICZY po Movie
# Dlaczego? Bo serial ma wszystko co film + dodatkowe pola
class Series(Movie):
    def __init__(self, title, year, genre, season, episode):
        # Wywołuję konstruktor klasy nadrzędnej
        super().__init__(title, year, genre)
        
        # Dodaję nowe atrybuty specyficzne dla serialu
        self.season = season
        self.episode = episode

    def __str__(self):
        # Formatowanie S01E05 (dwucyfrowe)
        return f"{self.title} S{self.season:02d}E{self.episode:02d}"




# Tworzę bibliotekę (jedna lista na wszystko)
library = []

# Dodaję przykładowe dane
library.append(Movie("Pulp Fiction", 1994, "Crime"))
library.append(Movie("Inception", 2010, "Sci-Fi"))

library.append(Series("The Simpsons", 1989, "Animation", 1, 5))
library.append(Series("Breaking Bad", 2008, "Drama", 1, 1))


# Funkcja zwracająca tylko filmy
def get_movies():
    # Filtruję obiekty typu Movie, ale NIE Series
    # isinstance sprawdza typ obiektu
    movies = [item for item in library if isinstance(item, Movie) and not isinstance(item, Series)]
    
    # Sortuję alfabetycznie po tytule
    return sorted(movies, key=lambda x: x.title)


# Funkcja zwracająca tylko seriale
def get_series():
    # Filtruję tylko obiekty typu Series
    series = [item for item in library if isinstance(item, Series)]
    
    # Sortuję alfabetycznie
    return sorted(series, key=lambda x: x.title)


# Funkcja wyszukiwania po tytule
def search(title):
    # Przechodzę przez bibliotekę i porównuję tytuły (case insensitive)
    for item in library:
        if item.title.lower() == title.lower():
            return item
    return None  # jeśli nic nie znaleziono


# Funkcja generująca losowe odtworzenia
def generate_views():
    # Losuję element z biblioteki
    item = random.choice(library)
    
    # Losuję liczbę odtworzeń 1–100
    views = random.randint(1, 100)
    
    # Dodaję odtworzenia
    item.plays += views


# Funkcja uruchamiająca generate_views 10 razy
def generate_views_10_times():
    for _ in range(10):
        generate_views()


# Funkcja zwracająca najpopularniejsze tytuły
def top_titles(n, content_type=None):
    # Jeśli użytkownik chce tylko filmy
    if content_type == "movie":
        filtered = get_movies()
    
    # Jeśli tylko seriale
    elif content_type == "series":
        filtered = get_series()
    
    # Jeśli wszystko
    else:
        filtered = library

    # Sortuję malejąco po liczbie odtworzeń
    sorted_list = sorted(filtered, key=lambda x: x.plays, reverse=True)

    # Zwracam pierwsze n elementów
    return sorted_list[:n]


# -------------------
# PRZYKŁADOWE UŻYCIE
# -------------------

# Generuję losowe odtworzenia
generate_views_10_times()

# Wyświetlam top 3
top = top_titles(3)

for item in top:
    print(item, "| odtworzenia:", item.plays)