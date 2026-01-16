"""
Views - API endpoints ko handle karte hain.

Views ka kaam:
1. HTTP requests receive karna
2. Business logic execute karna
3. Response return karna
"""
from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView
from django_filters.rest_framework import DjangoFilterBackend
from .models import Complaint
from .serializers import (
    ComplaintSerializer,
    ComplaintStatusUpdateSerializer,
    ComplaintListSerializer
)


class ComplaintViewSet(viewsets.ModelViewSet):
   
    
    queryset = Complaint.objects.all()
    serializer_class = ComplaintSerializer
    permission_classes = [AllowAny]  # Production mein IsAuthenticated use karo
    lookup_field = 'case_no'  # Use case_no instead of pk
    lookup_url_kwarg = 'case_no'  # URL parameter name
    filter_backends = [
        DjangoFilterBackend,
        filters.SearchFilter,
        filters.OrderingFilter
    ]
    
    # Filtering - query parameters se filter kar sakte hain
    filterset_fields = ['status', 'priority', 'category', 'sub_category', 'type']
    
    # Search - multiple fields mein search kar sakte hain
    search_fields = [
        'case_no',
        'property_name',
        'invoice_no',
        'details',
        'branch',
        'shade',
        'line_item'
    ]
    
    # Ordering - sort karne ke liye
    ordering_fields = ['created_at', 'updated_at', 'case_date', 'priority', 'status']
    ordering = ['-case_date', '-created_at']  # Default ordering - newest first
    
    def get_serializer_class(self):
        """
        Different actions ke liye different serializers use karta hai.
        """
        if self.action == 'list':
            return ComplaintListSerializer  # List ke liye minimal data
        elif self.action == 'update_status':
            return ComplaintStatusUpdateSerializer  # Status update ke liye
        return ComplaintSerializer  # Default serializer
    
    def list(self, request, *args, **kwargs):
        
        queryset = self.filter_queryset(self.get_queryset())
        
        # Pagination automatically apply hoga (settings.py mein configured)
        page = self.paginate_queryset(queryset)
        if page is not None:
            serializer = self.get_serializer(page, many=True)
            return self.get_paginated_response(serializer.data)
        
        serializer = self.get_serializer(queryset, many=True)
        return Response({
            'status': 'success',
            'count': queryset.count(),
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    
    def create(self, request, *args, **kwargs):
        """
        Create a new complaint.
        
        Request Body:
        - All complaint fields (except complaint_id, created_at, updated_at)
        - complaint_id optional hai, agar nahi diya toh auto-generate hoga
        """
        serializer = self.get_serializer(data=request.data)
        
        if serializer.is_valid():
            # Save complaint
            complaint = serializer.save()
            
            # Success response
            return Response({
                'status': 'success',
                'message': 'Complaint created successfully.',
                'data': ComplaintSerializer(complaint).data
            }, status=status.HTTP_201_CREATED)
        
        # Validation errors
        return Response({
            'status': 'error',
            'message': 'Validation failed.',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    def retrieve(self, request, *args, **kwargs):
        """
        Get a single complaint by case_no.
        
        URL: /api/complaints/{case_no}/
        """
        try:
            complaint = self.get_object()
        except Exception as e:
            return Response({
                'status': 'error',
                'message': 'Complaint not found.',
                'detail': str(e)
            }, status=status.HTTP_404_NOT_FOUND)
        
        serializer = self.get_serializer(complaint)
        return Response({
            'status': 'success',
            'data': serializer.data
        }, status=status.HTTP_200_OK)
    
    def update(self, request, *args, **kwargs):
        """
        Full update of a complaint (PUT request).
        """
        complaint = self.get_object()
        
        serializer = self.get_serializer(complaint, data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            return Response({
                'status': 'success',
                'message': 'Complaint updated successfully.',
                'data': serializer.data
            }, status=status.HTTP_200_OK)
        
        return Response({
            'status': 'error',
            'message': 'Validation failed.',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    def partial_update(self, request, *args, **kwargs):
        """
        Partial update of a complaint (PATCH request).
        """
        complaint = self.get_object()
        
        serializer = self.get_serializer(complaint, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            return Response({
                'status': 'success',
                'message': 'Complaint updated successfully.',
                'data': serializer.data
            }, status=status.HTTP_200_OK)
        
        return Response({
            'status': 'error',
            'message': 'Validation failed.',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=True, methods=['patch'], url_path='status')
    def update_status(self, request, case_no=None):
        """
        Custom action to update only complaint status.
        
        URL: /api/complaints/{case_no}/status/
        Method: PATCH
        Body: {"Status": "In Progress"}
        """
        complaint = self.get_object()
        serializer = self.get_serializer(complaint, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            return Response({
                'status': 'success',
                'message': 'Complaint status updated successfully.',
                'data': ComplaintSerializer(complaint).data
            }, status=status.HTTP_200_OK)
        
        return Response({
            'status': 'error',
            'message': 'Validation failed.',
            'errors': serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
    def destroy(self, request, *args, **kwargs):
        """
        Delete a complaint.
        
        URL: /api/complaints/{case_no}/
        Method: DELETE
        """
        complaint = self.get_object()
        complaint.delete()
        
        return Response({
            'status': 'success',
            'message': 'Complaint deleted successfully.'
        }, status=status.HTTP_200_OK)


class SubCategoryView(APIView):
    """
    API endpoint to get sub-categories based on category.
    """
    permission_classes = [AllowAny]
    
    def get(self, request):
        category = request.query_params.get('category', '')
        
        subcategories = []
        if category == 'Quality':
            subcategories = [choice[0] for choice in Complaint.QUALITY_SUBCATEGORY_CHOICES]
        elif category == 'Commercial':
            subcategories = [choice[0] for choice in Complaint.COMMERCIAL_SUBCATEGORY_CHOICES]
        elif category == 'Others':
            subcategories = [choice[0] for choice in Complaint.OTHERS_SUBCATEGORY_CHOICES]
        
        return Response({
            'status': 'success',
            'category': category,
            'subcategories': subcategories
        }, status=status.HTTP_200_OK)
