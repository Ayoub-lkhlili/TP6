from film import Film, FavorisFilms

if __name__ == "__main__":
    # Création de films
    film1 = Film("Inception", "Christopher Nolan", 2010, 8.8)
    film2 = Film("Le Seigneur des Anneaux", "Peter Jackson", 2001, 9.0)
    film3 = Film("La Dolce Vita", "Federico Fellini", 1960, 9.5)

    # Sérialisation JSON
    print(film1.to_json())

    # Est classique ?
    print(f"{film3.titre} est classique ?", film3.est_classique())

    # Tri des films par note
    films = [film1, film2, film3]
    films.sort()
    print("\nFilms triés par note :")
    for f in films:
        print(f"{f.titre} – {f.note}")

    # Gestion des favoris
    favoris = FavorisFilms()
    favoris.ajouter(film1)
    favoris.ajouter(film3)

    print("\nFavoris JSON :")
    print(favoris.to_json())

    # Reconstruction depuis JSON
    json_str = favoris.to_json()
    favoris_copy = FavorisFilms.from_json(json_str)
    print("\nFavoris reconstruits :")
    for f in favoris_copy.lister():
        print(f"{f.titre} – {f.note}")
