from django.db import models
from django.contrib.auth.models import User

class Food(models.Model):
    
    name = models.CharField(max_length=100)
    carbs = models.FloatField()
    protien = models.FloatField() 
    fats = models.FloatField() 
    calories = models.FloatField() 
    
    def __str__(self):
        return self.name
    
class Consume(models.Model):
    user = models.ForeignKey(User , on_delete=models.CASCADE)
    food_consumed = models.ForeignKey(Food , on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)  # New field to store quantity
    
    def __str__(self):
        return f"{self.food_consumed.name} - {self.quantity}"