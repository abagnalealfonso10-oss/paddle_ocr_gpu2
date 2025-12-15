from pathlib import Path
from paddleocr import PaddleOCR
from ocr_engine.ocr_debug_utils import save_ocr_debug_data, extract_paddle_output

ocr = PaddleOCR(
    lang="it",
    use_doc_orientation_classify=True, 
    use_doc_unwarping=True, 
    use_textline_orientation=True) # text detection + text recognition
# ocr = PaddleOCR(use_doc_orientation_classify=True, use_doc_unwarping=True) # text image preprocessing + text detection + textline orientation classification + text recognition
# ocr = PaddleOCR(use_doc_orientation_classify=False, use_doc_unwarping=False) # text detection + textline orientation classification + text recognition
# ocr = PaddleOCR(
#     text_detection_model_name="PP-OCRv5_mobile_det",
#     text_recognition_model_name="PP-OCRv5_mobile_rec",
#     use_doc_orientation_classify=False,
#     use_doc_unwarping=False,
#     use_textline_orientation=False) # Switch to PP-OCRv5_mobile models



def run_ocr(image_path, output_dir="output"):
    """
    Esegue OCR e restituisce:
      - testo estratto (via debug_utils)
      - percorso immagine generata da PaddleOCR
      - percorso JSON generato da PaddleOCR
    """

    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # --- 1. ESEGUI OCR ---
    result = ocr.predict(image_path)
    if not result:
        raise ValueError("OCR returned empty result")

    items, full_text = extract_paddle_output(result)
    _= save_ocr_debug_data(result)
    for res in result: 
        res.save_to_img("output") 
        res.save_to_json("output")
    
    
    return full_text