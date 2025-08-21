from django.urls import path
from . import views

urlpatterns = [
    path("shirts/", views.shirts_list, name="shirts_list"),
    path("shirts/<slug:slug>/", views.shirt_detail, name="shirt_detail"),
    path("pants/", views.pants_list, name="pants_list"),
    path("pants/<slug:slug>/", views.pant_detail, name="pant_detail"),
    path("extra/", views.extra_list, name="extra_list"),
    path("extra/<slug:slug>/", views.extra_detail, name="extra_detail"),
]
