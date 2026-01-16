"""
Complaints App URLs - API endpoints define karte hain.

Yahan sabhi complaint-related URLs ko configure karte hain.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ComplaintViewSet, SubCategoryView

# Router - ViewSet ke liye automatic URLs generate karta hai
router = DefaultRouter()
router.register(r'complaints', ComplaintViewSet, basename='complaint')

urlpatterns = [
    # Router URLs - automatically generate hote hain
    path('', include(router.urls)),
    # Dynamic sub-category endpoint
    path('subcategories/', SubCategoryView.as_view(), name='subcategories'),
]

"""
Router automatically yeh URLs generate karta hai:

GET    /api/complaints/                    → List all complaints
POST   /api/complaints/                    → Create new complaint
GET    /api/complaints/{case_no}/          → Get single complaint
PUT    /api/complaints/{case_no}/          → Full update complaint
PATCH  /api/complaints/{case_no}/         → Partial update complaint
DELETE /api/complaints/{case_no}/          → Delete complaint
PATCH  /api/complaints/{case_no}/status/   → Update status only
"""

