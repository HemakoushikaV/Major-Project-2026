from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include
from . import views # Import views from the config app


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home_view, name='home'), # Set home_view as the root
    path('products/', include('product.urls')), # Change product app URL to /products/
    path('cart/', include('cart.urls', namespace='cart')),
    path('orders/', include('orders.urls')),
    path('chatbot/', include('chatbot.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
