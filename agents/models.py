from django.db import models
from django.utils.text import slugify


class Agent(models.Model):
    full_name = models.CharField(max_length=120)
    slug = models.SlugField(max_length=130, unique=True, blank=True)
    role = models.CharField(max_length=100, default='Property Advisor')
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=30)
    specialties = models.CharField(
        max_length=200,
        blank=True,
        help_text='Comma-separated specialties (e.g. Residential Sales, Rentals).',
    )
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='agents/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['full_name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.full_name)
        super().save(*args, **kwargs)

    def specialty_list(self):
        return [s.strip() for s in self.specialties.split(',') if s.strip()]

    def __str__(self):
        return self.full_name
