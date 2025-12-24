from dataclasses import dataclass, asdict, replace
import json

# =========================
# Classe Film
# =========================
@dataclass(frozen=True, slots=True)
class Film:
    titre: str
    realisateur: str
    annee: int
    note: float  # entre 0 et 10

    # Sérialisation JSON
    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False)

    # Vérifie si le film est classique (avant 2000)
    def est_classique(self) -> bool:
        return self.annee < 2000

    # Reconstruction depuis JSON
    @staticmethod
    def from_json(json_str: str) -> "Film":
        data = json.loads(json_str)
        return Film(**data)

    # Comparaison par note (ordre croissant)
    def __lt__(self, other: "Film") -> bool:
        return self.note < other.note


# =========================
# Classe FavorisFilms
# =========================
class FavorisFilms:
    def __init__(self):
        self.films = []

    def ajouter(self, film: Film):
        self.films.append(film)

    def retirer(self, film: Film):
        self.films.remove(film)

    def lister(self):
        return self.films

    # Sérialisation complète de la collection
    def to_json(self) -> str:
        return json.dumps([asdict(f) for f in self.films], ensure_ascii=False)

    # Reconstruction depuis JSON
    @staticmethod
    def from_json(json_str: str) -> "FavorisFilms":
        data_list = json.loads(json_str)
        collection = FavorisFilms()
        for data in data_list:
            collection.ajouter(Film(**data))
        return collection
