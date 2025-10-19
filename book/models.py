from django.db import models
from django.urls import reverse
from django.core.validators import MinValueValidator,MaxValueValidator

class book(models.Model):
    GENERE_CHOICE =[
        ('friction', 'friction'),
        ('non_friction', 'non_friction'),
        ('science', 'science'),
        ('technology', 'technology'),
        ('history', 'history'),
        ('other', 'other'),
    ]
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    genre = models.CharField(max_length=100, choices=GENERE_CHOICE)
    isbn = models.CharField('ISBN',max_length=12,unique=True)
    published_date = models.DateField()
    average_rating=models.DecimalField(
        max_digits=3,
        decimal_places=2,
        validators=[MinValueValidator(0),MaxValueValidator(5)],
        default=0
    )
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
    
    def get_absolute_url(self):
        return reverse("book-detail", kwargs={"pk": self.pk})
    