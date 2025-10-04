from django.db import models
from authentication.models import CustomUser 
class Profile(models.Model):
    user = models.OneToOneField(CustomUser,  on_delete=models.CASCADE)
    name = models.CharField( max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name