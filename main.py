import gradio as gr
from diffusers import StableDiffusionPipeline
import torch 
import matplotlib.pyplot as plt

pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5",
    torch_dtype=torch.float16
).to("cpu")

prompt = "A girl sitting in the grass and reading a book named Radio Silence"

with torch.autocast("cuda"):
  image = pipe(prompt).images[0]

plt.imshow(image)
plt.axis("off")
plt.title("Generate by Stable Diffusion")
plt.show()