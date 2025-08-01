
from django.contrib import admin
from django.urls import path, include
from .import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.home, name = 'home'),
    path('musician_app/',include('musician.urls')),
    path('album_app/',include('album.urls')),
    path('Register/',include('accounts.urls')),
    path('musician/<slug:musi_slug>', views.home, name = 'filtered_items'),
]
