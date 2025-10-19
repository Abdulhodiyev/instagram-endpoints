from django.urls import path
from apps.accounts.views import RegisterView, UserListView

app_name = 'accounts'

urlpatterns = [
    path('', UserListView.as_view(), name='user-list'),
    path('register/', RegisterView.as_view(), name='user-register'),
]
