import importlib.util
import sys
import shutil

required_packages = {
    "cv2": "opencv-python",
    "pdf2image": "pdf2image",
    "PIL": "Pillow",
    "langchain": "langchain",
    "numpy": "numpy",
    "pytesseract": "pytesseract"
}

print(f"Checking python environment: {sys.executable}\n")

all_installed = True
for import_name, install_name in required_packages.items():
    spec = importlib.util.find_spec(import_name)
    if spec is None:
        print(f"❌ MISSING: {install_name}")
        all_installed = False
    else:
        print(f"✅ INSTALLED: {install_name}")

# Check for Poppler
if shutil.which("pdftoppm") or shutil.which("pdfinfo"):
    print("✅ POPPLER: Found in PATH")
else:
    print("⚠️ POPPLER: Not found in PATH (Required for pdf2image)")
    all_installed = False

if all_installed:
    print("\n🎉 You are ready to run executable.py!")
else:
    print("\n❌ Some dependencies are missing.")
