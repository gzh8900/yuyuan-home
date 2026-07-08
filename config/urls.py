from django.contrib import admin
from django.urls import path, include, re_path
from django.views.generic import TemplateView
from django.conf import settings
from django.conf.urls.static import static
from main import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/contact/', views.contact, name='contact'),
]

# In development, serve Vue frontend for all other routes
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.BASE_DIR / 'frontend' / 'dist')
    urlpatterns += [re_path(r'^.*', TemplateView.as_view(template_name='index.html'))]
