from django.shortcuts import render
from .models import Pokemon
from django.shortcuts import render, get_object_or_404

def pokemon_list(request):
    # On récupère tous les Pokémon triés par leur numéro de Pokédex
    pokemons = Pokemon.objects.all().order_by('pokedex_id')
    return render(request, 'pokemon/list.html', {'pokemons': pokemons})

def pokemon_detail(request, pk):
    # On récupère le Pokémon par sa clé primaire (pk)
    pokemon = get_object_or_404(Pokemon, pk=pk)
    return render(request, 'pokemon/detail.html', {'pokemon': pokemon})