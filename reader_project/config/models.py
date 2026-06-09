from django.db import models

class Story(models.Model):
    title = models.CharField(max_length=255)
    text = models.TextField()  # Holds long HTML
    read = models.BooleanField(default=False)
    readlater = models.BooleanField(default=False)
    favourite = models.BooleanField(default=False)
    currentReading = models.BooleanField(default=False)

    def __str__(self):
        return self.title

class Phrase(models.Model):
    text = models.TextField()
    story = models.ForeignKey(Story, on_delete=models.SET_NULL, null=True, blank=True, related_name='phrases')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text[:50]

class Blog(models.Model):
    title = models.CharField(max_length=255)
    text = models.TextField()  # Holds long HTML
    read = models.BooleanField(default=False)
    readlater = models.BooleanField(default=False)
    favourite = models.BooleanField(default=False)
    link = models.URLField(unique=True)

    def __str__(self):
        return self.title
