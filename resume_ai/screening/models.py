from django.db import models


class Resume(models.Model):
    name = models.CharField(max_length=100)
    resume = models.FileField(upload_to='resumes/')
    score = models.FloatField(default=0)

    def __str__(self):
        return self.name