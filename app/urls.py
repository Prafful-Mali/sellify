from django.urls import path, include
from .views import TaskView
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'tasks', TaskView, basename="task")

urlpatterns = [
    path('', include(router.urls))
]
