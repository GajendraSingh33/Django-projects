from django.db import models

# Create your models here.
class contact(models.Model):  # Model to store contact us form submissions. (added by gajju)
    name = models.CharField(max_length=255)
    email = models.EmailField()
    contact = models.CharField(max_length=10)
    message = models.TextField()
    date = models.DateField()

    def __str__(self):
        return self.name 