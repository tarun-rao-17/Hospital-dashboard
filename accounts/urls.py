from django.urls import path
from .views import signup, login_user, patient_dashboard, doctor_dashboard, logout_user

urlpatterns = [
    path('signup/', signup, name='signup'),
    path('login/', login_user, name='login'),
    path('patient-dashboard/', patient_dashboard, name='patient_dashboard'),
    path('doctor-dashboard/', doctor_dashboard, name='doctor_dashboard'),
    path('logout/', logout_user, name='logout'),
]
