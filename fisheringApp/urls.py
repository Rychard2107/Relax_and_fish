from django.urls import path
from .views import FisherCreateView, BeachView

app_name = 'fisheringApp'


urlpatterns = [
    path('register/', FisherCreateView.as_view(), name='register_fisher'),
    path('beach/', BeachView.as_view(), name='beach'),
]