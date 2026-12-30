from django.db import models
from django.urls import reverse
from django.utils.text import slugify


class Property(models.Model):
    LISTING_TYPE_CHOICES = [
        ('buy', 'For Sale'),
        ('rent', 'For Rent'),
    ]

    STATUS_CHOICES = [
        ('available', 'Available'),
        ('under_offer', 'Under Offer'),
        ('sold', 'Sold'),
        ('rented', 'Rented'),
    ]

    title = models.CharField(max_length=180)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    category = models.ForeignKey(
        'categories.Category',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='properties',
    )
    agent = models.ForeignKey(
        'agents.Agent',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='properties',
    )
    listing_type = models.CharField(max_length=10, choices=LISTING_TYPE_CHOICES, default='buy')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='available')
    price = models.DecimalField(max_digits=12, decimal_places=2)
    city = models.CharField(max_length=100)
    neighborhood = models.CharField(max_length=120, blank=True)
    address = models.CharField(max_length=255, blank=True)
    bedrooms = models.PositiveSmallIntegerField(default=0)
    bathrooms = models.PositiveSmallIntegerField(default=0)
    area_sqft = models.PositiveIntegerField(default=0, help_text='Total area in sq. ft.')
    description = models.TextField()
    image = models.ImageField(upload_to='properties/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Properties'
        ordering = ['-is_featured', '-created_at']

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)
            slug = base_slug
            counter = 1
            while Property.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f'{base_slug}-{counter}'
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('properties:detail', kwargs={'slug': self.slug})

    @property
    def location_display(self):
        if self.neighborhood:
            return f'{self.neighborhood}, {self.city}'
        return self.city

    @property
    def price_display(self):
        formatted = f'${self.price:,.0f}'
        return f'{formatted}/mo' if self.listing_type == 'rent' else formatted

    def __str__(self):
        return f'{self.title} ({self.get_listing_type_display()})'
