from django.urls import path
from .views import (
    ClienteCreateView,
    ClienteListView,
    ClienteUpdateView,
    ClienteDetailView,
    ClienteDeleteView,
)

urlpatterns = [
    path("form_cliente", ClienteCreateView.as_view(), name="form_cliente"),
    path("list_clientes", ClienteListView.as_view(), name="list_clientes"),
    path("form_cliente/<int:pk>", ClienteUpdateView.as_view(), name="update_cliente"),
    path("detail_cleinte/<int:pk>", ClienteDetailView.as_view(), name="detail_cliente"),
    path("delete_cliente/<int:pk>", ClienteDeleteView.as_view(), name="delete_cliente"),
]
