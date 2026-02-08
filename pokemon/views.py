from django.shortcuts import render
from .models import Pokemon

def pokemon_list(request):
    # On récupère tous les Pokémon triés par leur numéro de Pokédex
    pokemons = Pokemon.objects.all().order_by('pokedex_id')
    return render(request, 'pokemon/list.html', {'pokemons': pokemons})