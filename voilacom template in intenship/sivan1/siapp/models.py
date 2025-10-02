from django.db import models

# Create your models here.
class ProjectsSiva(models.Model):
    username = models.TextField()
    password = models.TextField(default='defautpasswordfortesting')
    email = models.TextField(blank=True)
    
    class Meta:
            db_table = 'project_siva'