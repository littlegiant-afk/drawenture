import pytest
from game.carte import Carte

def test_initialisation():
    carte = Carte("As de pique", "Carte la plus forte", "image1.png")
    assert carte.nom == "As de pique"
    assert carte.description == "Carte la plus forte"
    assert carte.image == "image1.png"

def test_getters_sans_image():
    carte = Carte("Roi de coeur", "Carte royale")
    assert carte.nom == "Roi de coeur"
    assert carte.description == "Carte royale"
    assert carte.image is None

def test_comparer_identiques():
    c1 = Carte("Dame de trèfle", "Belle carte", "img.png")
    c2 = Carte("Dame de trèfle", "Belle carte", "img.png")
    assert (c1 == c2) is True

def test_comparer_differentes():
    c1 = Carte("Dame de trèfle", "Belle carte", "img.png")
    c2 = Carte("Dame de trèfle", "Autre description", "img.png")
    assert (c1 == c2) is False

    c3 = Carte("Roi de coeur", "Belle carte", "img.png")
    assert (c1 == c3) is False

    c4 = Carte("Dame de trèfle", "Belle carte", "img2.png")
    assert (c1 == c4) is False

def test_eq_operator():
    c1 = Carte("Valet", "Description", None)
    c2 = Carte("Valet", "Description", None)
    c3 = Carte("Valet", "Autre description", None)

    assert (c1 == c2) is True
    assert (c1 == c3) is False

