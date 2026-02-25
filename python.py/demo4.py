from transformers import BlipProcessor,BlipForConditionalGeneration
from PIL import Image
import torch
a = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
b = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
image_path="C:\\Users\\Mohana\\OneDrive\\Pictures\\motuuu.jpeg"
c = Image.open(image_path)
d = a(c,return_tensors="pt")
e = b.generate(**d)
f = a.decode(e[0],skip_special_tokens=True)
print(f)