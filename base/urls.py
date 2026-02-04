from django.urls import path, index, include

urlpatterns = [
    path('', index, name='index'),
    path('', include('base.urls'))
]