from django.db import models

# Create your models here.
class author(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class book(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(author, on_delete=models.CASCADE, related_name='books_by_author')
    release_date = models.DateField()

    def __str__(self):
        return self.title