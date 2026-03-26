from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('products/', include('products.urls')),
    # ocupe lamba para redireccionar a la lista de productos cuando se acceda a la raíz del sitio
    path('', lambda request: redirect('products:list')),
]
