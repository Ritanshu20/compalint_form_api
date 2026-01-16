"""
UI URLs - Test UI ke liye URLs.
"""
from django.urls import path
from .views_ui import test_ui

urlpatterns = [
    path('', test_ui, name='test_ui'),
]


