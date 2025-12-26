from django.db import models

# Create your models here.



class Feed(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    uploader = models.CharField(max_length=100)

    def __str__(self):
        return self.title