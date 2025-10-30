# ecommerce/urls.py

from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from django.contrib.auth import views as auth_views
from django.shortcuts import redirect

def redirect_to_api_docs(request):
    return redirect('http://localhost:5000/docs')

urlpatterns = [
    # Admin panel
    path('admin/', admin.site.urls),

    # Shop app URLs (includes both old and API routes)
    path('shop/', include('shop.urls')),
    
    # Direct API access (alternative to /shop/api/)
    path('api/', include('shop.urls')),  # Add this line
    path('api/', include('shop.api_urls')),
    # Redirect root URL to /shop/
    path('', lambda request: redirect('shop:home'), name='home'),

    # Authentication URLs
    path('login/', auth_views.LoginView.as_view(template_name='shop/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='/shop/'), name='logout'),
    path('accounts/', include('django.contrib.auth.urls')),
    path('docs/', redirect_to_api_docs, name='api_docs'),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)