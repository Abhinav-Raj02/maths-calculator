import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract"

from PIL import Image
import cv2
import numpy as np

class OCRService:
    def preprocess(self, image_path):
        img = cv2.imread(image_path, 0)
        img = cv2.resize(img, None, fx=2, fy=2)
        img = cv2.GaussianBlur(img, (5,5), 0)
        _, img = cv2.threshold(img, 150, 255, cv2.THRESH_BINARY_INV)
        cv2.imwrite(image_path, img)

    def extract_expression(self, image_path):
        self.preprocess(image_path)

        config = "--oem 3 --psm 6 -c tessedit_char_whitelist=0123456789xX+-*/=^()."
        text = pytesseract.image_to_string(Image.open(image_path), config=config)

        return text.strip()
