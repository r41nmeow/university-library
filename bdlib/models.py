from django.db import models

class libBD(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    date = models.DateTimeField()
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return self.title




