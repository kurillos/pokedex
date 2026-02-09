from django.shortcuts import render
from .models import Pokemon
from django.shortcuts import render, get_object_or_404

def pokemon_list(request):
    # 1. On récupère d'abord tous les Pokémon
    pokemons = Pokemon.objects.all().order_by('pokedex_id')
    
    # 2. On récupère le texte tapé dans la barre de recherche (le 'name' de l'input)
    query = request.GET.get('search')
    
    # 3. Si l'utilisateur a tapé quelque chose, on filtre la liste
    if query:
        # icontains permet de chercher sans se soucier des majuscules/minuscules
        pokemons = pokemons.filter(name__icontains=query)
    
    return render(request, 'pokemon/list.html', {'pokemons': pokemons})

def pokemon_detail(request, pk):
    # On récupère le Pokémon par sa clé primaire (pk)
    pokemon = get_object_or_404(Pokemon, pk=pk)
    return render(request, 'pokemon/detail.html', {'pokemon': pokemon})