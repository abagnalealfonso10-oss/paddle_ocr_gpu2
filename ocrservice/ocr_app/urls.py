from django.urls import path
from .views import ocr_text

urlpatterns = [
    path("ocr/", ocr_text, name="ocr-text"),
]
