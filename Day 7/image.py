from diffusers import StableDiffusionPipeline
import torch
from PIL import Image

# Load model (cartoon-friendly)
model_id = "runwayml/stable-diffusion-v1-5"

pipe = StableDiffusionPipeline.from_pretrained(
    model_id,
    torch_dtype=torch.float16
)

pipe = pipe.to("cuda")  # use "cpu" if no GPU

# Text prompt (you can change this)
prompt = "A cartoon style illustration of a student learning Python on a laptop, colorful, cute, digital art"

# Generate image
image = pipe(prompt).images[0]

# Save image
image.save("cartoon_image.png")

print("Cartoon image generated and saved as cartoon_image.png")