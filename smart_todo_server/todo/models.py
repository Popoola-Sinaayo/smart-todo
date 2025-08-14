from django.db import models

# Create your models here.

class Tasks(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    category = models.CharField(max_length=100, blank=True, null=True)
    priority_score = models.IntegerField(default=0)
    deadline = models.DateTimeField(blank=True, null=True)
    status = models.CharField(max_length=50, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title
    

class ContextEntries(models.Model):
    # task = models.ForeignKey(Tasks, related_name='context_entries', on_delete=models.CASCADE)
    content = models.CharField()
    source = models.CharField(max_length=100, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    processed_insights = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.content} from {self.source}"

class Categories(models.Model):
    tag = models.CharField(max_length=100)
    category = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.category} for {self.task.title}"


class UserPreferences(models.Model):
    preferences = models.JSONField()

    def __str__(self):
        return f"Preferences for {self.preferences}"