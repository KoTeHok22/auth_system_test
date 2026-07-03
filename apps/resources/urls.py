from django.urls import path
from .views import ResourceListView, ResourceDetailView

urlpatterns = [
    path('resources/', ResourceListView.as_view(), name='resource-list'),
    path('resources/<int:resource_id>/', ResourceDetailView.as_view(), name='resource-detail'),
]
