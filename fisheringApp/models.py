from django.contrib.auth.models import AbstractUser
from django.db import models

class FishingRod(models.Model):
    name = models.CharField(max_length=100, default="Vara de pesca básica")
    bob = models.CharField(max_length=100, null=True, blank=True)  # boia
    line = models.CharField(max_length=100, null=True, blank=True)  # linha
    bait = models.CharField(max_length=100, null=True, blank=True)  # isca
    hook = models.CharField(max_length=100, null=True, blank=True)  # anzol
    fishingLevel = models.IntegerField(default=1)  # nível de pesca

    def __str__(self):
        return self.name

class Fisher(AbstractUser):
    name = models.CharField(max_length=100)
    fishing_rod = models.OneToOneField(
        FishingRod,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    groups = models.ManyToManyField(
        'auth.Group',
        related_name='fisher_users',
        blank=True
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='fisher_users',
        blank=True
    )

    def __str__(self):
        return self.username
