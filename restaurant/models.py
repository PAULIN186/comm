from django.db import models

# Create your models here
# --- Restaurants ---
class Restaurant(models.Model):
    nom = models.CharField(max_length=100)
    adresse = models.CharField(max_length=200, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    image = models.URLField(blank=True, null=True)
    
    def __str__(self):
        return self.nom

# --- Types de repas ---
class TypeRepas(models.Model):
    nom = models.CharField(max_length=100)
    image = models.URLField(blank=True, null=True)
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='types')

    def __str__(self):
        return f"{self.nom} ({self.restaurant.nom})"
   

# --- Repas ---
class Repas(models.Model):
    nom = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    prix = models.DecimalField(max_digits=6, decimal_places=2)
    image = models.URLField(blank=True, null=True)
    type_repas = models.ForeignKey(TypeRepas, on_delete=models.CASCADE, null=True)
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, null=True)


    def __str__(self):
        return f"{self.nom} - {self.type_repas.nom}"

# --- Commandes ---
class Commande(models.Model):
    repas = models.ForeignKey(Repas, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField(default=1)
    date_commande = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.repas.nom} x {self.quantite}"


    
