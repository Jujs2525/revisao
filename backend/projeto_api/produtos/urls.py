from django.urls import path
from . import views

urlpatterns = [
    path('categorias/', views.CategoriaList.as_view(), name='categoria-list'),
    path('categorias/<int:pk>/', views.CategoriaDetail.as_view(), name='categoria-detail'),
    path('produtos/', views.ProdutosList.as_view(), name='produtos-list'),
    path('produtos/<int:pk>/', views.ProdutosDetail.as_view(), name='produtos-detail'),
]