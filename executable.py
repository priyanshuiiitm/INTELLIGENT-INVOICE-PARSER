import os
import cv2
from utils.pdf_utils import pdf_to_images
from ocr.ocr_engine import run_ocr
from utils.layout_utils import zone_words
from utils.viz_utils import draw_ocr_results
from extraction.rule_extractor import extract_fields
if __name__=="__main__":
    pdf_path="Data/Samples/p2.pdf"
    output_dir="Data/Raw/invoices"
    debug_dir = "Data/Debug"
    os.makedirs(debug_dir, exist_ok=True)

    image_paths=pdf_to_images(pdf_path, output_dir, dpi=200)
    for img_path in image_paths:
        print(f"\nProcessing: {img_path}")
        image=cv2.imread(img_path)
        if image is None:
            print(f"Error: Could not read image at {img_path}. Skipping.")
            continue

        h,w,_=image.shape
        words=run_ocr(img_path)
        print(f"Found {len(words)} words on this page.")

        # Save a debug image with bounding boxes drawn on it
        debug_image_path = os.path.join(debug_dir, os.path.basename(img_path))
        draw_ocr_results(image, words, debug_image_path)
        print(f"Saved debug image to: {debug_image_path}")

        if not words:
            print("No words found, skipping zoning for this page.")
            continue

        zoned_words=zone_words(words,h)
        fields=extract_fields(zoned_words)
        print("\n=== EXTRACTED FIELDS ===")
        for k,v in fields.items():
            print(f"{k}:{v}")
        print("\n--- OCR + ZONING RESULT ---")
        for zone,items in zoned_words.items():
            print(f"\n[{zone.upper()}]")
            for w in items[:5]:
                print(w)
