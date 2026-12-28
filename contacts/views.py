from django.shortcuts import render, redirect
from contacts import models


def create_contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')

        models.Contact.objects.create(name=name, email=email)

    contacts = models.Contact.objects.all()
    return render(request, 'create_contact.html', {'contacts': contacts})


def update_contact(request, id):
    contact = models.Contact.objects.get(id=id)

    if request.method == 'POST':
        contact.name = request.POST.get('name')
        contact.email = request.POST.get('email')
        contact.save()

    return redirect('create_contact')


def delete_contact(request, id):
    contact = models.Contact.objects.get(id=id)
    contact.delete()

    return redirect('create_contact')