# Image Analysis

## 1. Objective
The objective of this component is to analyze Lebanese tourism images using Gemini multimodal AI.

## 2. Dataset
- Initial images collected: 18
- Valid images: 18
- Invalid images: 0
- Duplicate images: 0

## 3. Preprocessing
Images were validated using Python and Pillow. Images smaller than 200x200 pixels and exact duplicates were excluded.

## 4. AI Model
- Model: gemini-3.5-flash-lite
- Library: google-genai
- Temperature: 0
- Output format: Structured JSON

## 5. Object Detection and Attributes
Each image was analyzed to identify exactly three objects.

Each object includes:
- Label
- Confidence score
- Bounding box
- Color
- Size
- Position

## 6. Results
- Images analyzed: 18
- Objects detected: 54
- Attributes: 162
- Unique object labels: 44
- Failed images: 0

## 7. Visualizations
Annotated images and statistical CSV files were generated and saved in the outputs directory.

## 8. Limitations
Some object labels, bounding boxes, and attributes may require manual verification. Model predictions are not guaranteed to be perfectly accurate.

## 9. Conclusion
The image analysis pipeline successfully processed 18 Lebanese tourism images and generated structured object detection results and visual outputs.