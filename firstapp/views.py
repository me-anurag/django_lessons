from django.shortcuts import render
from django.http import HttpResponse
from django.contrib import messages
from django.shortcuts import render, redirect
from .models import Note




# Create your views here.

def home(request):
    notes = Note.objects.all()
    return render(request, 'home/index.html', {'notes': notes})

def about(request):
    return HttpResponse("home/About page")

def login(request):
    return render(request,'home/login.html')

def  images(request):
    return render(request,'home/images.html')
def saveDataView(req):
    print(req.POST)
    title = req.POST.get("title", "")
    description = req.POST.get("description", "")

    if not title or not description:
            messages.error(req, "Fill all details")
            return redirect("/")
    
    note = Note(title = title, description = description)
    note.save()

    messages.success(req, "details saved")
    return redirect('/')
    # return HttpResponse(f"Details saved")


    # return HttpResponse(f"Details saved")

def indexView(req):
    notes = Note.objects.all()
    return render(req, "index.html", context={'notes':notes})


def deleteView(req,id):
    note = Note.objects.get(id=id)
    note.delete()
    messages.success(req,"Note deleted successfully")
    return redirect('/')

def editView(req,id):
    note = Note.objects.get(id=id)
    note.edit()
    messages.success(req,"Note deleted successfully")
    return redirect('/')