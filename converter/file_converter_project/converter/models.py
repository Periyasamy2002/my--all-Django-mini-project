from django.db import models

class FileConversion(models.Model):
    uploaded_file = models.FileField(upload_to='uploads/')
    converted_file = models.FileField(upload_to='converted/', null=True, blank=True)
    convert_to = models.CharField(max_length=10, choices=[
        ('pdf', 'PDF'),
        ('docx', 'Word'),
        ('txt', 'Text'),
        ('jpg', 'Image'),
    ])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.uploaded_file.name} to {self.convert_to}"
