from django.contrib.auth.models import AbstractUser
from django.db import models


class Bob(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    description = models.TextField(blank=True, null=True)  
    fishing_level = models.IntegerField(null=False, blank=False)
    bob_level = models.IntegerField(null=False, blank=False)
    effect = models.CharField(max_length=255, null=False, blank=False)
    price = models.IntegerField(null=False, blank=False)

    def __str__(self):
        return self.name


class Line(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    description = models.TextField(blank=True, null=True)  
    fishing_level = models.IntegerField(null=False, blank=False)
    line_level = models.IntegerField(null=False, blank=False)
    effect = models.CharField(max_length=255, null=False, blank=False)
    price = models.IntegerField(null=False, blank=False)

    def __str__(self):
        return self.name

class Bait(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    description = models.TextField(blank=True, null=True)  
    fishing_level = models.IntegerField(null=False, blank=False)
    bait_level = models.IntegerField(null=False, blank=False)
    effect = models.CharField(max_length=255, null=False, blank=False)
    price = models.IntegerField(null=False, blank=False)

    def __str__(self):
        return self.name


class Hook(models.Model):
    name = models.CharField(max_length=100, null=False, blank=False)
    description = models.TextField(blank=True, null=True)  
    fishing_level = models.IntegerField(null=False, blank=False)
    hook_level = models.IntegerField(null=False, blank=False)
    effect = models.CharField(max_length=255, null=False, blank=False)
    price = models.IntegerField(null=False, blank=False)

    def __str__(self):
        return self.name


class FishingRod(models.Model):
    name = models.CharField(max_length=100, default="Vara de pesca básica")
    bob = models.OneToOneField(Bob, on_delete=models.SET_NULL, null=True, blank=True)  # boia
    line = models.OneToOneField(Line, on_delete=models.SET_NULL, null=True, blank=True)  # linha
    bait = models.OneToOneField(Bait, on_delete=models.SET_NULL, null=True, blank=True)  # isca
    hook = models.OneToOneField(Hook, on_delete=models.SET_NULL, null=True, blank=True)  # anzol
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
