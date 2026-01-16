"""
Custom Exception Handler - Ensure API always returns JSON.
"""
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status


def custom_exception_handler(exc, context):
    """
    Custom exception handler to ensure JSON responses.
    """
    # Call REST framework's default exception handler first
    response = exception_handler(exc, context)
    
    # If response is None, it means DRF couldn't handle it
    # Return a JSON response instead of HTML
    if response is None:
        return Response(
            {
                'status': 'error',
                'message': str(exc),
                'detail': 'An error occurred'
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
    
    # Customize the response data
    custom_response_data = {
        'status': 'error',
        'message': 'An error occurred',
        'errors': response.data
    }
    
    response.data = custom_response_data
    return response


