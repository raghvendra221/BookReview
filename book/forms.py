from django import forms
from book.models import book

class bookreview(forms.ModelForm):
    class Meta:
        model =book
        fields=['title',
                'author',
                'description',
                'genre',
                'isbn',
                'published_date']
        
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter book title'}),
            'author': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter author name'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Enter book description'}),
            'genre': forms.Select(attrs={'class': 'form-control'}),
            'isbn': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter ISBN number'}),
            'published_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }