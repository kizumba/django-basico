from django.shortcuts import render
from django.views.generic import (
    CreateView,
    ListView,
    UpdateView,
    DetailView,
    DeleteView,
)
from django.urls import reverse_lazy

from .models import Cliente


class ClienteListView(ListView):
    model = Cliente
    template_name = "list_clientes.html"


class ClienteCreateView(CreateView):
    model = Cliente
    fields = "__all__"
    template_name = "form_cliente.html"
    success_url = reverse_lazy("list_clientes")


class ClienteUpdateView(UpdateView):
    model = Cliente
    fields = ("nome", "email", "telefone", "profissao")
    template_name = "form_cliente.html"
    success_url = reverse_lazy("list_clientes")


class ClienteDetailView(DetailView):
    model = Cliente
    fields = "__all__"
    template_name = "detail_cliente.html"
    success_url = "list_clientes"


class ClienteDeleteView(DeleteView):
    model = Cliente
    template_name = "cliente_confirm_delete.html"
    success_url = reverse_lazy("list_clientes")
