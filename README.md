# Couch Guard

A Raspberry Pi camera watches the living-room couch. When the dog gets on it, the system detects it and plays a short, gentle sound to get him off.

The goal is the engineering behind it: detection that runs on a small edge device, built and evaluated on my own data, with honest measurement of how well each approach works.

The same problem structure (detect a body entering a defined zone, alert quickly, keep false alarms low) appears in patient bed-exit and fall monitoring.

## Planned approach

1. **Classical image processing:** background subtraction, thresholding, morphology and contours within the couch region. Fast, but expected to trigger on people, pillows and lighting changes.
2. **Pre-trained detector:** an existing model that already recognizes the "dog" class. *First test done, see [Early results](#early-results-pre-trained-detector-dec-2026).*
3. **Fine-tuned model:** transfer learning on my own dataset (dog on the couch, dog off it, people, empty couch; day and night).

## Early results: pre-trained detector (Dec 2026)

I tested a pre-trained object detector (SSDLite320 with MobileNetV3, trained on COCO) on photos from the project camera, a night-vision module with a strong color cast. Confidence threshold: 0.3.

| Input | Dog found, lights on | Dog found, dark |
|---|---|---|
| Color | 1 of 11 | 0 of 3 |
| Grayscale | **3 of 11** | 1 of 3 |

- **Grayscale worked better than color** on this small set, so it is the current default.
- **The dog is sometimes labeled "cat".** Counting either label, grayscale found him in 4 of 11 lit photos.
- **Speed:** about 0.11 s per image on a laptop. Not yet measured on the Raspberry Pi.

**Limitations:** the set is small, some photos were taken seconds apart, and it has no dog-free photos, so false alarms are not measured yet.

**Next:** collect photos of the dog on the couch, then fine-tune a model on images from this camera.

Code: [MobileNet.py](MobileNet.py). The test photos are not published, because they show the inside of a home.

## Evaluation plan

The three approaches will be compared on the same held-out test set:
- precision and recall
- false alarms per day
- missed detections
- time from the dog getting on the couch to detection
- frames per second on the Pi

## Hardware

- Raspberry Pi 4 Model B (4 GB)
- OV5647 camera module with IR LEDs (no IR-cut filter)

<img src="hardware.jpg" alt="Raspberry Pi 4 with the night-vision camera module" width="450">

*The Raspberry Pi with the camera module. The two pink lights are the infrared LEDs, which are almost invisible to the eye but show up on a phone camera.*

## Camera view

![View from the camera](vlcsnap-2026-12-18-15h44m11s781.png)

*View from an earlier camera position. The pink tint is expected: the camera has no IR-cut filter, so it can see in the dark using its IR LEDs, but daylight infrared shifts the colors.*

Setup details: [SETUP.md](SETUP.md)
