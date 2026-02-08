from django.db import models

class Pokemon(models.Model): # <--- Le nom doit être identique ici
    pokedex_id = models.IntegerField()
    name = models.CharField(max_length=100)
    image_url = models.URLField(max_length=200)
    type_1 = models.CharField(max_length=50)

    def __str__(self):
        return self.name