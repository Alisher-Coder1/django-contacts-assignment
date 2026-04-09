from django.shortcuts import render

def assistant_home(request):
    return render(request, "assistant_app/index.html")

def assistant_contacts(request):
    return render(request, "assistant_app/contacts.html")
