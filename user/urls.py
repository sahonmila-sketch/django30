from django.urls import path
from .views import koi, koi2, koi3

urlpatterns = [
    path('koi/', koi, name='koi'),
    path('koi2/', koi2, name='koi2'),
    path('koi3/', koi3, name='koi3'),
]