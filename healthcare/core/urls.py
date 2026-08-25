from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PatientViewSet, DoctorViewSet, mapping_view, RegisterView, LoginView

router = DefaultRouter()
router.register(r'patients', PatientViewSet, basename='patient')
router.register(r'doctors', DoctorViewSet, basename='doctor')

urlpatterns = [
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', LoginView.as_view(), name='login'),
    path('', include(router.urls)),
    path('mappings/', mapping_view, name='mapping-list'),
    path('mappings/patient/<int:patient_id>/', mapping_view, name='mapping-by-patient'),
    path('mappings/<int:mapping_id>/delete/', mapping_view, name='mapping-delete'),
]