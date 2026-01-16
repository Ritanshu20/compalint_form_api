"""
UI Views - Simple HTML UI for testing APIs.
"""
from django.shortcuts import render


def test_ui(request):
    """
    Render the test UI page.
    """
    return render(request, 'index.html')


