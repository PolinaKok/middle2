from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=255)

    def __iter__(self):
        yield 'id', self.id
        yield 'name', self.name

    def __str__(self):
        return self.name