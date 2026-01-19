import cv2
import pytesseract
from pytesseract import Output
def run_ocr(image_path):
    """
    Runs Tesseract OCR and returns word-level bounding boxes.
    """
    image=cv2.imread(image_path)
    if image is None:
        return []
    gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    data=pytesseract.image_to_data(gray,output_type=Output.DICT,config="--oem 3 --psm 6")
    words=[]
    n=len(data["text"])
    for i in range(n):
        text=data["text"][i].strip()
        conf=int(data["conf"][i])
        if text=="" or conf<40:
            continue
        x=data["left"][i]
        y=data["top"][i]
        w=data["width"][i]
        h=data["height"][i]
        words.append({
            "text":text,
            "bbox":[x,y,x+w,y+h],
            "confidence":conf/100.0
        })
    return words