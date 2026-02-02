from django.shortcuts import render
from django.http import HttpResponse
from datetime import datetime
from django.contrib import messages # to display flash messages

# Create your views here.
def home(request):
    return render(request, 'index.html')
    # return HttpResponse('this is home page')

def about(request):
    return render(request, 'about.html')
    # return HttpResponse('this is about page')

def services(request):
    return render(request, 'services.html')

def kulfi(request):
    return render(request, 'kulfi.html')

def softy(request):
    return render(request, 'softy.html')

def specials(request):
    return render(request, 'specials.html')

def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        contact = request.POST.get('contact')
        message = request.POST.get('message')
        datetime_now = datetime.now()
        print(name, email, contact, message)
        # saving data to database (added by gajju)
        from home.models import contact
        contact_entry = contact(name=name, email=email, contact=contact, message=message, date=datetime.today())
        contact_entry.save()
        messages.success(request, "your message has been sent.")

    return render(request, 'contact.html')
    # return HttpResponse('this is contact page')