import pytest
from random import seed
from game.deck import Deck, CarteDejaExistanteDansLeDeck, DeckEstVideException, CarteNonPresente
from game.carte import Carte

@pytest.fixture
def cartes_exemple():
    c1 = Carte("As", "Pique")
    c2 = Carte("Roi", "Cœur")
    c3 = Carte("10", "Trèfle")
    c4 = Carte("Dame", "Carreau")
    c5 = Carte("Valet", "Trèfle")
    return c1, c2, c3, c4, c5

def test_ajout_et_presence(cartes_exemple):
    deck = Deck()
    carte = cartes_exemple[0]
    deck.ajouter(carte)
    assert carte in deck.cartes

def test_ajouter_doublon_renvoie_exception(cartes_exemple):
    deck = Deck()
    carte = cartes_exemple[0]
    deck.ajouter(carte)
    with pytest.raises(CarteDejaExistanteDansLeDeck):
        deck.ajouter(carte)

def test_piocher_retire_carte(cartes_exemple):
    deck = Deck(*cartes_exemple[:3])
    premiere = cartes_exemple[0]
    piochee = deck.piocher()
    assert piochee == premiere
    assert piochee not in deck.cartes

def test_piocher_deck_vide_renvoie_exception():
    deck = Deck()
    with pytest.raises(DeckEstVideException):
        deck.piocher()

def test_defausser_inexistante_renvoie_exception(cartes_exemple):
    deck = Deck(*cartes_exemple[:2])
    carte_absente = cartes_exemple[2]
    with pytest.raises(CarteNonPresente):
        deck.retirer(carte_absente)

def test_defausser_avec_deck_vide_renvoie_exception():
    deck = Deck()
    with pytest.raises(DeckEstVideException):
        deck.retirer()

def test_melanger_deck(cartes_exemple):
    seed(42)
    deck = Deck(*cartes_exemple[:4])
    ordre_initial = deck.cartes.copy()

    deck.melanger()

    assert sorted(deck.cartes, key=lambda x: (x.nom, x.description)) == sorted(ordre_initial, key=lambda x: (x.nom, x.description))
    assert deck.cartes != ordre_initial, "Le deck n'a pas été mélangé (ordre inchangé)."