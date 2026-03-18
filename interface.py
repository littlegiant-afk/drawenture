from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.image import Image
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.core.window import Window

from game.deck import Deck
from game.carte import Carte
import json
import os

Window.size = (400, 700)

def charger_cartes_depuis_json(chemin):
    with open(chemin, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [Carte(**c) for c in data]

class CarteWidget(BoxLayout):
    def __init__(self, carte, jouer_callback, **kwargs):
        super().__init__(orientation="vertical", size_hint=(1, 1), **kwargs)
        self.carte = carte
        self.image = Image(source=carte.image, size_hint=(1, 0.7))
        self.add_widget(self.image)
        self.add_widget(Label(text=carte.nom, size_hint=(1, 0.1)))
        self.add_widget(Button(text="Jouer", on_press=lambda _: jouer_callback(carte), size_hint=(1, 0.2)))

class JeuInterface(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", spacing=10, padding=10, **kwargs)
        self.deck = Deck(*charger_cartes_depuis_json("cartes.json"))
        self.main_joueur = []

        self.label_effet = Label(text="Effet : ", size_hint=(1, 0.1))
        self.add_widget(self.label_effet)

        self.cadre_main = BoxLayout(orientation="horizontal", size_hint=(1, 0.6), spacing=5)
        self.add_widget(self.cadre_main)

        bouton_piocher = Button(text="Piocher", size_hint=(1, 0.1))
        bouton_piocher.bind(on_press=lambda _: self.piocher())
        self.add_widget(bouton_piocher)

        self.piocher_initialement()

    def piocher_initialement(self):
        self.deck.melanger()
        for _ in range(3):
            self.piocher()

    def piocher(self):
        if len(self.deck) == 0:
            self.label_effet.text = "Le deck est vide"
            return
        if len(self.main_joueur) >= 5:
            self.label_effet.text = "Tu as déjà 5 cartes"
            return
        self.main_joueur.append(self.deck.piocher())
        self.mettre_a_jour_main()

    def jouer_carte(self, carte):
        if carte in self.main_joueur:
            self.main_joueur.remove(carte)
            self.label_effet.text = f"Effet : {carte.description}"
            self.mettre_a_jour_main()

    def mettre_a_jour_main(self):
        self.cadre_main.clear_widgets()
        for carte in self.main_joueur:
            self.cadre_main.add_widget(CarteWidget(carte, self.jouer_carte))

class JeuApp(App):
    def build(self):
        return JeuInterface()


