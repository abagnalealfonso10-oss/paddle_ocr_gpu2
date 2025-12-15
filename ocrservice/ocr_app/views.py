from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.core.files.storage import FileSystemStorage

from ocr_engine.paddle_engine import run_ocr  # il tuo modulo OCR


@api_view(["POST"])
def ocr_text(request):
    # Verifica che esista un file
    if "image" not in request.FILES:
        return Response({"error": "Missing 'image' file"}, status=400)

    image = request.FILES["image"]

    # Salvo solo la copia dell'immagine in input → il tuo modulo penserà al resto
    fs = FileSystemStorage(location="media/input")
    fs.base_url = "/media/input/"
    filename = fs.save(image.name, image)

    # Path completo del file salvato
    filepath = fs.path(filename)

    # Eseguo OCR (il tuo run_ocr restituisce SOLO il testo)
    text = run_ocr(filepath)

    return Response({
        "text": text
    })
