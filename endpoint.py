import requests

url = "http://127.0.0.1:8000/ocr/"

# Inserisci qui il nome della tua immagine
image_path = "test6.jpg"

with open(image_path, "rb") as img:
    files = {"image": img}
    response = requests.post(url, files=files)

print("\nSTATUS:", response.status_code)
print("\nRESPONSE:\n", response.json())
