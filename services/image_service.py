from PIL import Image

class ImageService:
    def save(self, image_data, path="input.png"):
        img = Image.fromarray(image_data.astype("uint8"))
        img.save(path)
        return path
