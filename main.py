import torch
from PIL import Image
from transformers import AutoTokenizer, AutoModelForCausalLM
from torchvision import transforms

# Check for CUDA availability
device = "cuda" if torch.cuda.is_available() else "cpu"

# Initialize the tokenizer and model
tokenizer = AutoTokenizer.from_pretrained("Salesforce/blip-image-captioning-large")
model = AutoModelForCausalLM.from_pretrained("Salesforce/blip-image-captioning-large").to(device)

# Image transformation pipeline
transform = transforms.Compose([
    transforms.Resize((384, 384)),
    transforms.ToTensor(),
    transforms.Normalize((0.485, 0.456, 0.406), (0.229, 0.224, 0.225))
])

# Synthetic image data (replace with actual image loading)
# This creates a dummy image (3x256x256)
dummy_image_data = torch.rand(3, 256, 256)
dummy_image = Image.fromarray((dummy_image_data.numpy() * 255).astype('uint8').transpose(1, 2, 0))

# Preprocess the image
image = transform(dummy_image).unsqueeze(0).to(device)

# Generate the caption
with torch.no_grad():
    caption_ids = model.generate(image, max_length=50)

caption = tokenizer.decode(caption_ids[0], skip_special_tokens=True)

# Allergen detection (very basic example)
allergens = ["nuts", "dairy", "gluten"]
allergen_present = any(allergen in caption.lower() for allergen in allergens)

# Print the results
print(f"Caption: {caption}")
if allergen_present:
    print("Warning: Potential allergens detected in the image description.")
else:
    print("No common allergens detected in the image description.")