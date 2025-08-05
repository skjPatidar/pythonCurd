from django.urls import path
from . import views

from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('department/', views.deparatmentApi),  # adjust as needed
    path('department/<int:id>/', views.deparatmentApi),  # for detail view or update/delete


    path('employee/', views.empolyeeApi),  # adjust as needed
    path('employee/<int:id>/', views.empolyeeApi),  # for detail view or update/delete

    path('employee/SaveFile/', views.SaveFile),
]
