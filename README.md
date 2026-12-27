# Lebanese Tourism – Multimodal LLM Pipeline

## Project Overview
This project analyzes Lebanese tourism-related Instagram content using a shared Multimodal Large Language Model (Gemini).

The project includes three modalities:
- Text Analysis: Sentiment Analysis and Named Entity Recognition.
- Image Analysis: Object Detection and Attribute Extraction.
- Speech Analysis: Arabic speech transcription.

## Image Analysis – Celine Kalot

### Dataset
- 18 filtered tourism images.
- 54 detected objects.
- 162 extracted attributes.
- 0 failed images during the analysis run.

### Methodology
Images were collected, filtered, and analyzed using the shared Gemini LLM client.

For each image, the model identifies exactly three objects and extracts:
- Object label.
- Confidence score.
- Bounding box coordinates.
- Color.
- Size.
- Position.

### Implementation
The image analysis pipeline uses Python and Object-Oriented Programming.

Main components:
- `src/image/image_analyzer.py`
- `src/image/detected_object.py`
- `src/image/run_image_analysis.py`
- `src/image/annotate_images.py`
- `src/image/create_image_statistics.py`

### Outputs
- `outputs/image_objects.json`
- `outputs/annotated/`
- `outputs/tables/image_objects.csv`
- `outputs/tables/image_statistics.csv`
- `outputs/tables/object_frequency.csv`
- `outputs/image_quality_review.csv`

### Run Image Analysis

Activate the virtual environment and run:

```bash
python -m src.image.run_image_analysis
```

To generate annotated images:

```bash
python -m src.image.annotate_images
```

To generate statistics:

```bash
python -m src.image.create_image_statistics
```

## Shared Gemini Module

The project uses a centralized Gemini client located at:

`src/llm/gemini_client.py`

The API key is stored privately in `.env` and must never be committed to GitHub.

## Installation

Install dependencies using:

```bash
pip install -r requirements.txt
```

Create a `.env` file containing:

```text
GEMINI_API_KEY=your_api_key_here
```

## Team Contributions

- Hala Serhan: Text Analysis.
- Celine Kalot: Image Analysis.
- Sara Dia: Speech Analysis.

## Notes
AI-generated detections may contain errors. Results should be interpreted with awareness of model limitations.

## AI Assistance
AI assistance was used in the text analysis component for coding, debugging, data review, evaluation-label assistance and documentation.
