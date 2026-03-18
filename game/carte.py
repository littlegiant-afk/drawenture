"""
Ce module contient la clase Carte
"""

class Carte:
    """
    Classe représentant une Carte de jeu
    """

    def __init__(self, nom: str, description: str, image=None) -> None:
        """
        Pour instancier une carte
        """
        self._nom_c = nom
        self._description = description
        self._ima = image

    @property
    def nom(self) -> str:
        """
        getter du nom
        """
        return self._nom_c

    @property
    def description(self) -> str:
        """
        getter de la description
        """
        return self._description

    @property
    def image(self):
        """
        getter de l'image
        """
        return self._ima

    def __eq__(self, une_carte) -> bool:
        """
        retourne vrai si deux cartes sont identiques
        """
        if not isinstance(une_carte, Carte):
            return NotImplemented
        return (
        self._nom_c == une_carte.nom and
        self._description == une_carte.description and
        self._ima == une_carte.image
        )

    def __str__(self):
        """
        retourne un string du l'objet
        """
        return f"nom : {self._nom_c} \n description : {self._description}"
