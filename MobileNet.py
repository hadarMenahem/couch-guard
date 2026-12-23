from torchvision.models.detection import ssdlite320_mobilenet_v3_large, SSDLite320_MobileNet_V3_Large_Weights
from PIL import Image, ImageDraw
import torch 
import time
from pathlib import Path

weights = SSDLite320_MobileNet_V3_Large_Weights.DEFAULT
model = ssdlite320_mobilenet_v3_large(weights=weights)
model.eval()
print("loaded")

filenames = sorted(Path("dog-light").glob("*.png"))

preprocess = weights.transforms()
categories = weights.meta["categories"]

Path("results").mkdir(exist_ok=True)
for filename in filenames:
    print("---", filename)
    img = Image.open(filename)

    img = img.convert("RGB")
    img = img.convert("L").convert("RGB")

    
    tensor = preprocess(img)

    start = time.perf_counter()
    with torch.no_grad():            
        predictions = model([tensor])

    # print (predictions)
    end = time.perf_counter()
    print("seconds:", end - start)

    result = predictions[0]
    scores = result["scores"]
    labels = result["labels"]
    boxes = result["boxes"]

    draw = ImageDraw.Draw(img)

    for label,score, box in zip(labels,scores, boxes):
        if score > 0.3:
            print (categories[label], score.item())
            draw.rectangle(box.tolist(), outline="red", width=3)
            draw.text((box[0].item(), box[1].item()), categories[label], fill="yellow")

    img.save(Path("results") / filename.name)
