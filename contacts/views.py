from django.shortcuts import render
from contacts import models

# Create your views here.
def creat_contact(request):
    if request.method == 'GET':
        contacts = models.Contact.objects.all()
        return render(request, 'create_contact.html',{'contacts':contacts})