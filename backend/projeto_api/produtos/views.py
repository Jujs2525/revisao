from django.shortcuts import render

from rest_framework import generics
from .models import Categoria, Produtos
from .serializers import CategoriaSerializer, ProdutosSerializer


class CategoriaDetail(generics.RetrieveUpdateDestroyAPIView): #des
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer

class CategoriaList(generics.ListCreateAPIView):
    queryset = Categoria.objects.all()
    serializer_class = CategoriaSerializer

class ProdutosList(generics.ListCreateAPIView):
    queryset = Produtos.objects.all()
    serializer_class = ProdutosSerializer
    
class ProdutosDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Produtos.objects.all()
    serializer_class = ProdutosSerializer
