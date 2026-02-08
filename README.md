# 📱 Mon Pokédex Django

Un projet d'apprentissage pour maîtriser **Python**, **Django** et la consommation d'**API REST**.

## 🚀 Fonctionnalités
- Récupération automatique des 151 premiers Pokémon via la [PokéAPI](https://pokeapi.co/).
- Traduction automatique des noms en **Français**.
- Interface d'administration pour gérer la base de données.
- (En cours) Affichage web avec des cartes stylisées.

## 🛠️ Installation et Lancement

Si vous souhaitez tester ce projet localement :

### 1. Cloner le projet
```bash
git clone [https://github.com/ton-pseudo/pokedex.git](https://github.com/ton-pseudo/pokedex.git)
cd pokedex

### 2. Créer l'environnement virtuel
python -m venv venv
# Sur Windows
.\venv\Scripts\activate
# Sur Mac/Linux
source venv/bin/activate

### 3. Installer les dépendances
pip install -r requirements.txt

### 4. Configurer la base de données
python manage.py migrate

### 5. Importer les données
python import_pokemon.py

### 6. Lancer le serveur
python manage.py runserver

Rendez-vous sur http://127.0.0.1:8000/