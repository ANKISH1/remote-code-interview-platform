from django.db import models
import uuid
from django.conf import settings
from problems.models import Problem


# Create your models here.
class Interview(models.Model):
    interviewer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="interviews"
    )

    problem  = models.ForeignKey(
        Problem,
        on_delete=models.PROTECT,
        related_name = "interviews",
        null=True
    )

    access_token = models.UUIDField(
        default = uuid.uuid4,
        unique = True,
        editable=False
    )

    candidate_name = models.CharField(
        max_length=100,
        blank=True
    )
    
    candidate_email = models.EmailField(
        blank=True
    )

    is_active = models.BooleanField(default=True)

    created_at = models.DateTimeField(auto_now_add =True)

    def __str__(self):
        return f"Interview{self.id} by {self.interviewer.username}"