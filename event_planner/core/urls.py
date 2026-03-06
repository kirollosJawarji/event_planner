from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('about/', views.about),
    path('events/', views.get_all_events),
    path('events/create/', views.create_event),
    path('events/<uuid:event_id>/', views.get_event),
    path('events/<uuid:event_id>/update/', views.update_event),
    path('events/<uuid:event_id>/delete/', views.delete_event),
]