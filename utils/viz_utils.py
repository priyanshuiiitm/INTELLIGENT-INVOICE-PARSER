import cv2
import os

def draw_ocr_results(image,words,save_path):
    for w in words:
        x1,y1,x2,y2=w["bbox"]
        cv2.rectangle(image,(x1,y1),(x2,y2),(0,255,0),2)
        cv2.putText(
            image,
            w["text"],
            (x1,y1-5),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.4,
            (0,0,255),
            1
        )
    cv2.imwrite(save_path,image)
