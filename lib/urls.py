from xml.etree.ElementInclude import include
from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from bdlib.views import main, about, library

urlpatterns = [
    path('admin', admin.site.urls),
    path('', main, name='main'),
    path('about', about, name='about'),
    path('lib', library, name='lib'),

]  + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
