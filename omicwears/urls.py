from django.urls import path,include
from omicwears import views

urlpatterns = [
    path('',views.home, name= 'home'),
    path('about',views.about, name= 'about'),
    path('faq',views.faq ,name= 'faq'),
    path('contact',views.contactus ,name= 'contact'),
]