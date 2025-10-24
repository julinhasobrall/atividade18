from django.urls import re_path
from . import views

urlpatterns = [
    re_path(r'^arquivo/(?P<nome>[\w-]+)\.(?P<ext>pdf|txt|docx)/$', views.arquivo, name='arquivo'),
]
