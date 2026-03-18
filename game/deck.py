"""
module contenant la classe Deck et Jeu ainsi que des exceptions.
"""

from game.carte import Carte
from typing import List
from random import shuffle

class CarteDejaExistanteDansLeDeck (Exception):
    """
    exception si un Carte existe déjà dans le Deck
    """

class DeckEstVideException (Exception):
    """
    exception  si le Deck est vide
    """

class CarteNonPresente (Exception):
    """
    exception si la carte n'est pas présente dans le deck ou la defausse
    """

class CollectionCartes:
    """
    Classe représentant une collection de Carte
    """

    def __init__(self, *cartes: Carte) -> None:
        """
        intancier un deck
        """
        self._cartes = []
        for carte in cartes:
            self.ajouter(carte)

    @property
    def cartes(self) -> List[Carte]:
        """
        getter du deck
        """
        return self._cartes

    @property
    def est_vide(self) -> bool:
        """
        retourne vrai si la collection est vide
        """
        return len(self._cartes) == 0

    def __len__(self) -> int:
        """
        retourne la taille de la collectionde carte
        """
        return len(self._cartes)

    def __contains__(self, carte) -> bool:
        """
        retourne vraie si le deck contient la carte
        """
        return carte in self._cartes

    def ajouter(self, carte: Carte) -> None:
        """
        ajoute la Carte au Deck, lève une exception si elle y est déjà
        """
        if carte in self._cartes:
            raise CarteDejaExistanteDansLeDeck("Elle est déjà présente")
        self._cartes.append(carte)

    def retirer(self, carte: Carte) -> None:
        """
        retire une Carte spécifique de la collection
        """
        for i, crt in enumerate(self._cartes):
            if crt == carte:
                self._cartes.pop(i)
                return
        raise CarteNonPresente(f"{carte} n'est pas présente")


class Deck (CollectionCartes):
    """
    Classe représentant un Deck
    """

    def retirer(self, carte: Carte=None) -> None:
        """
        retire une Carte spécifique de la collection
        """

        if self.est_vide:
            raise DeckEstVideException("est vide")
            return

        if carte is None:
            return self._cartes.pop(0)

        for i, crt in enumerate(self._cartes):
            if crt == carte:
                self._cartes.pop(i)
                return
        
        raise CarteNonPresente(f"{carte} n'est pas présente")

    def piocher(self) -> Carte:
        """
        permet de piocher une Carte et la retire du Deck
        lève une exception si la pioche est vide
        """
        if not self._cartes:
            raise DeckEstVideException("Le deck est vide")
        return self._cartes.pop(0)

    def melanger(self) -> None:
        """
        mélange l'ordre des Carte aléatoirement
        """
        shuffle(self._cartes)


class Main (CollectionCartes):
    """
    classe représentant la main du Joueur
    """

    def jouer_carte(self, carte) -> Carte:
        """
        joue la carte voulue
        """
        for i, crt in enumerate(self._cartes):
            if crt == carte:
                return self._cartes.pop(i)

        raise CarteNonPresente(f"{carte} n'est pas présente")

class Defausse (CollectionCartes):
    """
    classe qui représente la défausse
    """

    def vider(self) -> None:
        """
        vide la Defausse
        """
        self._cartes = []
