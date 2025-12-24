from dataclasses import dataclass, asdict, replace
import json

# =========================
# Classe Livre
# =========================
@dataclass(frozen=True, slots=True)
class Livre:
    titre: str
    auteur: str
    annee: int
    prix: float

    # Sérialisation JSON
    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False)

    # Extension : promo
    def promo(self, prix_reduit: float) -> "Livre":
        if prix_reduit < 0:
            raise ValueError("Le prix réduit doit être positif.")
        return replace(self, prix=prix_reduit)

    # Comparaison par prix (ordre croissant)
    def __lt__(self, other: "Livre") -> bool:
        return self.prix < other.prix

    # Chargement depuis JSON
    @staticmethod
    def from_json(json_str: str) -> "Livre":
        data = json.loads(json_str)
        return Livre(**data)


# =========================
# Programme principal
# =========================
if __name__ == "__main__":
    # Création de livres
    livre1 = Livre("1984", "George Orwell", 1949, 9.90)
    livre2 = Livre("Le Petit Prince", "Antoine de Saint-Exupéry", 1943, 12.50)
    livre3 = Livre("Python 101", "John Doe", 2021, 25.0)

    # Sérialisation JSON
    print(livre1.to_json())

    # Promo
    livre1_promo = livre1.promo(7.50)
    print(livre1_promo.to_json())

    # Comparaison
    livres = [livre1, livre2, livre3, livre1_promo]
    livres.sort()  # tri par prix croissant
    print("\nLivres triés par prix :")
    for l in livres:
        print(f"{l.titre} – {l.prix} €")

    # Reconstruction depuis JSON
    json_str = livre2.to_json()
    livre2_copy = Livre.from_json(json_str)
    print("\nLivre reconstruit depuis JSON :", livre2_copy)
