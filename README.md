# Couch Guard

A Raspberry Pi camera watches the living-room couch. When the dog gets on it, the system detects it and plays a short, gentle sound to get him off.

The goal is the engineering behind it: detection that runs on a small edge device, built and evaluated on my own data, with honest measurement of how well each approach works.

The same problem structure (detect a body entering a defined zone, alert quickly, keep false alarms low) appears in patient bed-exit and fall monitoring.

## Planned approach

1. **Classical image processing:** background subtraction, thresholding, morphology and contours within the couch region. Fast, but expected to trigger on people, pillows and lighting changes.
2. **Pre-trained detector:** an existing model that already recognizes the "dog" class.
3. **Fine-tuned model:** transfer learning on my own dataset (dog on the couch, dog off it, people, empty couch; day and night).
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

## Camera view

![View from the camera](vlcsnap-2026-12-18-15h44m11s781.png)

*View from the chosen camera position. The pink tint is expected: the camera has no IR-cut filter, so it can see in the dark using its IR LEDs, but daylight infrared shifts the colors.*

Setup details: [SETUP.md](SETUP.md)
