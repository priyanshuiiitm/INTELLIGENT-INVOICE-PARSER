import os
import time
from typing import List
from pdf2image import convert_from_path
from PIL import Image
def pdf_to_images(
        pdf_path:str,
        output_dir:str,
        dpi:int =300
) -> List[str]:
    """
    Convert a PDF into images (one per page).

    Args:
        pdf_path (str): Path to input PDF
        output_dir (str): Directory to save images
        dpi (int): Resolution for image conversion

    Returns:
        List[str]: List of saved image file paths
    """
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(f"File not found: {pdf_path}")
    os.makedirs(output_dir,exist_ok=True)
    start_time=time.time()
    images=convert_from_path(pdf_path,dpi=dpi)
    saved_paths=[]
    base_name=os.path.splitext(os.path.basename(pdf_path))[0]
    for idx,img in enumerate(images):
        image_name=f"{base_name}_page_{idx+1}.png"
        image_path=os.path.join(output_dir,image_name)
        if img.mode!="RGB":
            img=img.convert("RGB")
        img.save(image_path,format="PNG")
        saved_paths.append(image_path)
    elapsed_time=round(time.time()-start_time,3)
    print(f"[PDF→IMG] {pdf_path}")
    print(f"[PDF→IMG] Pages converted: {len(saved_paths)}")
    print(f"[PDF→IMG] Time taken: {elapsed_time}s")
    return saved_paths
