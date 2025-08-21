from django.shortcuts import render,HttpResponse,redirect
from django.contrib import messages
from .forms import ContactForm1
from .models import ContactForm 

def contactus(request):
    if request.method == 'POST':
        form = ContactForm1(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request,"Your message has been sent successfully!")
            return redirect('contact')
    else:
        form = ContactForm1()
    return render(request, 'contact.html', {'form': form})

def home(request):
    return render(request,'index.html')
def about(request):
    return render(request,'about.html')
def faq(request):
    return render (request,'faq.html')