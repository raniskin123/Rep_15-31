from django.db import models

class File(models.Model):
    owner = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    content = models.FileField(upload_to='files/')

    def __str__(self):
        return self.content.name
