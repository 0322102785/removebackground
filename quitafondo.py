from rembg import remove  
from PIL import Image

input_path = r'Jerome-Powell.jpg'  
output_path = r'Jerome-Powell.png'

input = Image.open(input_path)  
output = remove(input)  
output.save(output_path)  
Image.open(output_path)
