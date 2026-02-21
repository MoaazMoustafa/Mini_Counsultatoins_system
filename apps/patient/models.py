from django.db import models


class Patient(models.Model):
    full_name = models.CharField(max_length=255)
    date_of_birth = models.DateField()
    email = models.EmailField(unique=True)

    class Meta:
        ordering = ["id"]

    def __str__(self):
        return self.full_name
