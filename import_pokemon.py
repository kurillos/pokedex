import requests
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pokedex_project.settings')
django.setup()

from pokemon.models import Pokemon

def get_french_name(pokemon_data):
    # L'API sépare les données "statistiques" et les données "espèce"
    species_url = pokemon_data['species']['url']
    species_res = requests.get(species_url).json()
    
    # On cherche le nom français dans la liste des noms
    for entry in species_res['names']:
        if entry['language']['name'] == 'fr':
            return entry['name']
    return pokemon_data['name'].capitalize() # Backup au cas où

def fetch_pokemon_data(limit=151):
    url = f"https://pokeapi.co/api/v2/pokemon?limit={limit}"
    response = requests.get(url)
    
    if response.status_code == 200:
        data = response.json()
        for entry in data['results']:
            p_res = requests.get(entry['url']).json()
            
            # Appel à notre nouvelle fonction pour le nom FR
            name_fr = get_french_name(p_res)
            
            obj, created = Pokemon.objects.update_or_create(
                pokedex_id=p_res['id'],
                defaults={
                    'name': name_fr,
                    'image_url': p_res['sprites']['front_default'],
                    'type_1': p_res['types'][0]['type']['name']
                }
            )
            print(f"Importé : {name_fr}")

if __name__ == "__main__":
    fetch_pokemon_data()