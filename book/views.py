from django.shortcuts import render,redirect
from book.forms import bookreview
from book.models import book
from django.contrib import messages


def book_create(req):
    if req.method=='POST':
        form= bookreview(req.POST)
        if form.is_valid():
            form.save()
            messages.success(req,'Book Created Successfully')
            return redirect('book-list')
    else:
        form =bookreview()
    return render(req,'book/book_form.html',{'form':form})

#without filter
# def book_list(req):
#     books =book.objects.all().order_by('-created_at')
#     return render(req,'book/book_list.html',{'books':books})

#Applying filter
def book_list(req):
    genre = req.GET.get('genre')
    # Get all distinct genres to show filter buttons at top
    genres = book.objects.values_list('genre', flat=True).distinct()
    
    if genre:
        books =book.objects.filter(genre=genre).order_by('-created_at')
    
    else:
        books =book.objects.all().order_by('-created_at')
     
    return render(req, 'book/book_list.html', {
        'books': books,
        'genres': genres,
        'selected_genre': genre
    })


def  book_detail(req,pk):
    Book= book.objects.get(pk=pk)
    return render(req,'book/book_detail.html',{'book':Book})

def book_update(req,pk):
    Book= book.objects.get(pk=pk)
    if req.method=="POST":
        form= bookreview(req.POST,instance=Book)
        if form.is_valid():
            form.save()
            messages.success(req,'Book Updated Successfully')
            return redirect('book-list')
    else:
        form=bookreview(instance=Book)
    return render(req,'book/book_form.html',{'form':form})


def book_delete(req,pk):
    Book =book.objects.get(pk=pk)
    #one way of delete(without asking confimation)
    # if req.method=="POST":
    Book.delete()
    messages.success(req,'Book Deleted Successfully')
    return redirect('book-list')