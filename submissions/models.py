from django.db import models
from interviews.models import Interview

# Create your models here.
class Submission(models.Model):
    interview = models.ForeignKey(
        Interview,
        on_delete=models.CASCADE,
        related_name= "submissions"
    )

    code = models.TextField()
    status = models.CharField(max_length=10)
    passed = models.IntegerField()
    total = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.status} ({self.passed}/{self.total})"