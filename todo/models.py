from django.db import models
from django.conf import settings
from django.utils.text import slugify

from django.utils import timezone

class Prompt(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete = models.CASCADE
    )

    prompt = models.CharField(max_length = 50)
    response = models.TextField(blank=True)
    created_at = models.DateTimeField(default=timezone.now )

    def __str__(self):
        return f'{self.user} - {self.prompt[:50]}'


# Create your models here.
class Task(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete = models.CASCADE
    )

    prompt =  models.ForeignKey(Prompt,
    related_name='prompts',
    on_delete=models.CASCADE, null=True)

    task = models.CharField(max_length = 100)
    

    def __str__(self):
        return f"{self.user.username} added task: '{self.task}' "
    
# class Promptnew(models.Model):
#     user = models.ForeignKey(
#         settings.AUTH_USER_MODEL,
#         on_delete = models.CASCADE
#     )

#     prompt = models.CharField(max_length = 50)
#     response = models.TextField(blank=True)
#     created_at = models.DateTimeField(default=timezone.now )

#     def __str__(self):
#         return f'{self.user} - {self.prompt[:50]}'
    
