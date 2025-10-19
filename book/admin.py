from django.contrib import admin
from book.models import book

@admin.register(book)
class BppkAdmin(admin.ModelAdmin):
    list_display=('title','author','isbn')
