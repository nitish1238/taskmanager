from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework.serializers import ValidationError as DRFValidationError
import logging

logger = logging.getLogger(__name__)

def custom_exception_handler(exc, context):
    """
    Custom exception handler for DRF
    """
    # Call REST framework's default exception handler first
    response = exception_handler(exc, context)
    
    # If response is None, it's an unhandled exception
    if response is None:
        if isinstance(exc, DjangoValidationError):
            # Handle Django validation errors
            data = {
                'error': {
                    'code': 400,
                    'message': 'Validation error',
                    'details': exc.message_dict if hasattr(exc, 'message_dict') else str(exc)
                }
            }
            response = Response(data, status=status.HTTP_400_BAD_REQUEST)
        else:
            # Log unhandled exceptions
            logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
            
            data = {
                'error': {
                    'code': 500,
                    'message': 'Internal server error',
                    'details': str(exc) if context['request'].method == 'GET' else 'An unexpected error occurred'
                }
            }
            response = Response(data, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    else:
        # Customize the error response format
        customized_response = {
            'error': {
                'code': response.status_code,
                'message': response.data.get('detail', 'An error occurred'),
                'details': response.data
            }
        }
        response.data = customized_response
    
    return response