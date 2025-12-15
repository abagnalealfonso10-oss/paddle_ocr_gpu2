import json
import cv2
import numpy as np
from pathlib import Path

def extract_paddle_output(res):
    res = res[0]  

    texts = res.get("rec_texts", [])
    boxes = res.get("rec_boxes", [])
    scores = res.get("rec_scores", [])

    output = []
    for t, b, s in zip(texts, boxes, scores):
        output.append({
            "text": t,
            "bbox": b.tolist() if hasattr(b, "tolist") else b,
            "score": float(s)
        })

    return output, " ".join(texts)


def save_ocr_debug_data(result, output_dir="ocr_debug", basename="ocr"):
    """
    Salva:
    - immagine preprocessata di PaddleOCR
    - immagine con bounding box (correttamente gestiti)
    - file JSON con testo, confidenze e bbox
    """

    if not result:
        raise ValueError("Risultato OCR vuoto.")

    data = result[0]

    # --- crea cartella output ---
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    # =============================
    # 1) Immagine preprocessata
    # =============================
    pre_img = data["doc_preprocessor_res"]["output_img"]
    pre_path = output_dir / f"{basename}_preprocessed.png"
    cv2.imwrite(str(pre_path), pre_img)

    # =============================
    # 2) Bounding box
    # =============================
    boxes = data["dt_polys"]

    img_with_boxes = pre_img.copy()

    for box in boxes:
        # FIX: converti a int32 per OpenCV
        box = np.array(box, dtype=np.int32)
        pts = box.reshape((-1, 1, 2))
        cv2.polylines(img_with_boxes, [pts], True, (0, 255, 0), 2)

    boxes_path = output_dir / f"{basename}_preprocessed_boxes.png"
    cv2.imwrite(str(boxes_path), img_with_boxes)

    # =============================
    # 3) JSON del testo + bbox
    # =============================
    texts = data["rec_texts"]
    scores = data["rec_scores"]

    json_items = []
    for text, score, box in zip(texts, scores, boxes):
        json_items.append({
            "text": text,
            "confidence": float(score),
            "bbox": np.array(box, dtype=np.int32).tolist()
        })

    json_path = output_dir / f"{basename}.json"
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(json_items, f, indent=2, ensure_ascii=False)

    print("\n=== Debug OCR salvato ===")
    print(f"Immagine preprocessata: {pre_path}")
    print(f"Immagine con bounding box: {boxes_path}")
    print(f"JSON del risultato: {json_path}")

    return {
        "preprocessed_image": str(pre_path),
        "boxed_image": str(boxes_path),
        "json_output": str(json_path)
    }
