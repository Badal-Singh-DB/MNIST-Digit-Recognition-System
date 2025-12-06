
import numpy as np

def preprocess_image(image):
    image = image.reshape(1, 28, 28)
    image = image / 255.0
    return image
