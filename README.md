# Lebanese Tourism — Multimodal LLM Pipeline

## 1. Project Overview

This project analyzes Lebanese tourism-related Instagram content using Python and Google's multimodal Large Language Model, Gemini 3.5 Flash-Lite.

The project combines three complementary analysis modalities:

- **Text Analysis:** Sentiment classification and Named Entity Recognition (NER).
- **Image Analysis:** Object detection and visual attribute extraction.
- **Speech Analysis:** Lebanese Arabic speech-to-text transcription.

Additional features include sentiment analysis and NER on generated speech transcripts, system integration and validation, and an interactive multimodal analytics dashboard.

---

## 2. Team Members

| Member | Primary Responsibility |
|---|---|
| Hala Serhan | Text Analysis |
| Celine Kalot | Image Analysis |
| Sara Dia | Speech Analysis |

Additional project-wide contributions include shared repository and workspace organization, shared LLMClient development, system integration, live component testing and interactive dashboard development.

---

## 3. Dataset Summary

| Modality | Initial Dataset | Final Dataset |
|---|---|---|
| Text | 833 Instagram comments | 337 comments |
| Image | Collected tourism images | 18 images |
| Speech | 9 Instagram reels | 5 audio recordings |

### Text Dataset Filtering

- Raw comments collected: 833
- Initially cleaned comments: 820
- Approved comments: 552
- Final filtered dataset: 337

### Speech Dataset

- Five Lebanese Arabic audio recordings.
- Occasional English and French words.
- Total duration: 318.26 seconds.
- Audio format: WAV, 16 kHz mono.

---

## 4. Technologies and Tools

- Python
- Google Gemini API
- Google GenAI SDK
- Apify API
- FFmpeg
- Pydantic
- Pandas
- Matplotlib
- Plotly
- Streamlit
- Python-dotenv
- GitHub
- Notion

---

## 5. Shared Gemini Module

The project uses a centralized Gemini module located at:

`src/llm/gemini_client.py`

### Model Configuration

| Property | Configuration |
|---|---|
| Provider | Google |
| Model | Gemini 3.5 Flash-Lite |
| Model ID | gemini-3.5-flash-lite |
| Model Type | Multimodal LLM |
| Temperature | 0 in shared LLMClient and NER |
| Response Format | Structured JSON |
| Validation | Pydantic and task-specific validation |

The shared module supports text, image and audio analysis.

Its LLMClient implementation includes:

- Centralized API connection and model configuration.
- Secure API key management.
- Structured JSON response validation.
- SHA-256-based local caching.
- Automatic retries with exponential backoff.
- Invalid response tracking.
- Token usage logging.
- Estimated API cost logging.
- Processing time measurement.

A compatibility function supports existing text analysis scripts.

API keys are stored locally in private `.env` files and must never be committed to GitHub.

---

## 6. Text Analysis — Hala Serhan

### Methodology

Instagram comments were collected using Python and the Apify Instagram Comments Scraper.

The workflow included:

- Data cleaning and anonymization.
- Relevance filtering and manual approval.
- Preliminary multilingual language detection.
- Sentiment classification.
- Named Entity Recognition.
- Batch processing and structured response validation.
- Checkpoint-based progress saving.
- Evaluation and visualization.

### Final Results

| Sentiment | Count | Percentage |
|---|---:|---:|
| Positive | 261 | 77.45% |
| Neutral | 49 | 14.54% |
| Negative | 27 | 8.01% |
| Total | 337 | 100% |

### Named Entity Recognition

| Entity Type | Mentions |
|---|---:|
| LOC — Location | 82 |
| ORG — Organization | 17 |
| PER — Person | 8 |
| Total | 107 |

### Evaluation

- Evaluation sample: 60 comments.
- Matching classifications: 49/60.
- Sample accuracy: 81.67%.
- Macro F1-score: approximately 0.82.

Evaluation labels were AI-assisted and human-reviewed rather than independently established ground-truth labels.

### Main Scripts

- `src/text/sentiment_analysis.py`
- `src/text/ner_analysis.py`
- `src/text/entity_statistics.py`
- `src/text/final_visualization.py`

### Main Outputs

- `data/comments.csv`
- `outputs/text_results.csv`
- `outputs/text/top_entities.csv`
- `outputs/text/final_sentiment_pie.png`
- `outputs/text/final_sentiment_bar.png`
- `outputs/text/entity_distribution.png`
- `outputs/text/confusion_matrix.png`
- `outputs/text/evaluation_metrics.csv`

---

## 7. Image Analysis — Celine Kalot

### Dataset and Results

- 18 filtered tourism images.
- 54 detected objects.
- 162 extracted attributes.
- 44 unique object labels.
- Three detected objects per image.
- Zero failed images during the analysis run.

### Methodology

Images were collected, filtered and analyzed using the shared Gemini LLMClient.

For each image, the model identifies three objects and extracts:

- Object label.
- Confidence score.
- Bounding box coordinates.
- Color.
- Size.
- Position.

Structured results were validated using Pydantic. Annotated images and statistical summaries were generated for visual inspection and quality review.

### Main Scripts

- `src/image/image_analyzer.py`
- `src/image/detected_object.py`
- `src/image/run_image_analysis.py`
- `src/image/annotate_images.py`
- `src/image/create_image_statistics.py`

### Main Outputs

- `outputs/image_objects.json`
- `outputs/annotated/`
- `outputs/tables/image_objects.csv`
- `outputs/tables/image_statistics.csv`
- `outputs/tables/object_frequency.csv`
- `outputs/image_quality_review.csv`

---

## 8. Speech Analysis — Sara Dia

### Methodology

Instagram reels were collected using Python and the Apify API.

Audio streams were extracted using FFmpeg and converted to WAV format at 16 kHz mono.

Five selected recordings were transcribed using Gemini 3.5 Flash-Lite through the shared LLMClient.

Structured JSON responses were validated using Pydantic, and the transcripts were manually reviewed against the original recordings.

### Final Results

| Metric | Result |
|---|---:|
| Selected recordings | 5 |
| Successful transcriptions | 5 |
| Completion rate | 100% |
| Total audio duration | 318.26 seconds |
| Average batch processing time | 19.37 seconds |
| Temporary API errors recovered | 2 |
| Cache hits during batch | 1 |
| Recorded invalid JSON responses | 0 |
| Final failed transcriptions | 0 |

All five recordings were identified as Lebanese Arabic.

The generated transcripts generally preserved the intended meaning, despite occasional Arabic word recognition errors and English transliteration.

Quantitative WER and CER were not calculated.

### Main Scripts

- `src/scraping/scrape_audio.py`
- `src/scraping/extract_audio.py`
- `src/speech/transcribe_speech.py`
- `src/speech/plot_speech.py`

### Main Outputs

- `data/raw/speech/reels_metadata.json`
- `outputs/transcripts/`
- `outputs/transcripts.csv`
- `outputs/figures/audio_duration.png`
- `outputs/figures/processing_time.png`

---

## 9. Bonus — Transcript Sentiment Analysis and NER

The five generated speech transcripts were further analyzed for sentiment and named entities using Gemini.

### Results

- Analyzed transcripts: 5
- Positive transcripts: 100%
- Average model-reported sentiment confidence: 93.6%
- Total named entity mentions: 23

| Entity Type | Mentions |
|---|---:|
| LOC — Location | 15 |
| ORG — Organization | 6 |
| PER — Person | 2 |

Confidence scores represent model estimates rather than independently measured classification accuracy.

Entity counts represent raw model-generated mentions and may include repetitions or classification errors.

### Main Scripts

- `src/speech/analyze_transcripts.py`
- `src/speech/plot_transcript_analysis.py`

### Main Outputs

- `outputs/transcript_analysis.csv`
- `outputs/figures/transcript_sentiment.png`
- `outputs/figures/transcript_ner.png`

---

## 10. System Integration and Validation

The three analysis components were integrated within a shared Python project.

The central integration script validates existing datasets and analysis outputs and supports representative live component testing.

### Integration Results

| Component | Validated Results | Status |
|---|---|---|
| Text Analysis | 337 comments | Passed |
| Image Analysis | 18 images and 54 objects | Passed |
| Speech Analysis | 5 transcripts | Passed |
| Bonus Transcript Analysis | 5 transcripts | Passed |

### Live Component Tests

| Test | Status |
|---|---|
| Text Sentiment Analysis | Passed |
| Text Named Entity Recognition | Passed |
| Image Analysis | Passed |
| Speech Transcription | Passed |

All four representative live component tests passed successfully.

Complete datasets were not reprocessed during integration testing, preserving the original results and minimizing unnecessary API usage.

### Integration Files

- `run_pipeline.py`
- `outputs/integration_report.json`

---

## 11. Bonus — Interactive Multimodal Dashboard

An interactive analytics dashboard was developed using Streamlit, Plotly and Pandas.

The dashboard consolidates the existing analysis results into five interactive tabs:

1. Project Overview
2. Text Analysis
3. Image Analysis
4. Speech Analysis
5. Integration Testing

### Dashboard Features

- Consolidated project statistics.
- Interactive sentiment and named entity charts.
- Comment search and sentiment filtering.
- Text evaluation metrics and confusion matrix.
- Object detection statistics.
- Original and annotated image comparison.
- Object attributes and confidence scores.
- Interactive Arabic transcript viewer.
- Downloadable transcripts and filtered text results.
- Bonus transcript sentiment and NER results.
- Integration testing results and downloadable report.

The dashboard operates on existing project outputs without requiring additional Gemini API requests or API credentials.

### Dashboard Files

- `dashboard.py`
- `.streamlit/config.toml`

---

## 12. Repository Structure

```text
lebanese-tourism-plds/
|
|-- .streamlit/
|   `-- config.toml
|
|-- data/
|   |-- audio/
|   |-- images/
|   |-- raw/
|   `-- comments.csv
|
|-- outputs/
|   |-- annotated/
|   |-- figures/
|   |-- tables/
|   |-- text/
|   |-- transcripts/
|   |-- image_objects.json
|   |-- image_quality_review.csv
|   |-- text_results.csv
|   |-- transcript_analysis.csv
|   |-- transcripts.csv
|   `-- integration_report.json
|
|-- prompts/
|
|-- src/
|   |-- evaluation/
|   |-- image/
|   |-- llm/
|   |-- scraping/
|   |-- speech/
|   `-- text/
|
|-- dashboard.py
|-- run_pipeline.py
|-- requirements.txt
|-- .gitignore
`-- README.md
```

Private API keys, caches and local audio recordings are not required for viewing the saved dashboard results.

---

## 13. Installation

### Step 1 — Clone the Repository

```bash
git clone https://github.com/saradia07/lebanese-tourism-plds.git
cd lebanese-tourism-plds
```

### Step 2 — Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

For macOS or Linux:

```bash
source .venv/bin/activate
```

### Step 3 — Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4 — Configure the Gemini API Key

Only required when performing fresh Gemini analysis or live API testing.

Create a private `.env` file in the project root containing:

```text
GEMINI_API_KEY=your_api_key_here
```

Never upload or commit the `.env` file to GitHub.

---

## 14. Execution Instructions

Run the following commands from the project root with the virtual environment activated.

### Launch the Interactive Dashboard

```bash
python -m streamlit run dashboard.py
```

Open:

http://localhost:8501

The dashboard uses existing results and does not require a Gemini API key.

### Validate Existing Results

```bash
python run_pipeline.py
```

This checks the existing datasets and saved outputs without making API requests.

### Perform Live Component Testing

```bash
python run_pipeline.py --smoke-test
```

This requires a valid Gemini API key, internet access and the relevant local input files, including `reel_01.wav` in `data/audio/`.

Live testing makes fresh Gemini API requests using representative samples.

Both integration commands regenerate the integration report. Running validation without the smoke-test option will not perform or retain live-test statuses in the newly generated report.

### Run Text Analysis

```bash
python -m src.text.sentiment_analysis
python -m src.text.ner_analysis
```

These commands require the appropriate intermediate processed datasets. Some intermediate files are not included in the repository.

The final saved text results can be inspected without rerunning these scripts.

### Run Image Analysis

```bash
python -m src.image.run_image_analysis
```

Generate annotated images:

```bash
python -m src.image.annotate_images
```

Generate statistics:

```bash
python -m src.image.create_image_statistics
```

### Run Speech Analysis

```bash
python -m src.speech.transcribe_speech
```

The original WAV recordings must be available locally in `data/audio/`.

Generate visualizations:

```bash
python -m src.speech.plot_speech
```

### Run Bonus Transcript Analysis

```bash
python -m src.speech.analyze_transcripts
```

Generate bonus visualizations:

```bash
python -m src.speech.plot_transcript_analysis
```

**Note:** Rerunning individual analysis scripts may consume API quota and overwrite existing output files. Back up the completed results before performing fresh analysis.

---

## 15. Limitations

- Limited dataset size and potential selection bias.
- Challenges in interpreting multilingual comments, sarcasm and emojis.
- Potential object detection and bounding box inaccuracies.
- Occasional Lebanese Arabic transcription errors.
- Inconsistent treatment of English words in Arabic speech.
- Named entity repetition and possible misclassification.
- Model-generated confidence scores are not independently measured accuracy.
- API quota limitations and temporary service errors.
- Limited generalizability beyond the selected Instagram tourism content.

The findings should be interpreted within the context of the selected dataset.

---

## 16. Team Contributions

- **Hala Serhan:** Comment collection, preprocessing, sentiment analysis, NER, evaluation, visualizations and text analysis documentation.
- **Celine Kalot:** Image collection, preprocessing, object detection, attribute extraction, annotation, statistical analysis, quality review and image analysis documentation.
- **Sara Dia:** Speech collection, audio extraction, transcription, evaluation, performance analysis, visualizations and bonus transcript analysis. Additional contributions include shared GitHub and Notion organization, shared LLMClient development, system integration, live component testing and interactive dashboard development.

All three team members contribute to project coordination, final reporting and presentation preparation.

---

## 17. AI Assistance

Generative AI assistance was used during the project for tasks including coding, debugging, prompt development, data review, evaluation-label assistance and documentation.

AI-generated analytical results were reviewed and interpreted with awareness of model limitations.

---

## 18. Conclusion

The project demonstrates the practical application of multimodal Large Language Models to Lebanese tourism-related Instagram content.

The combined text, image and speech analysis components provide complementary insights into audience sentiment, visual tourism content and spoken promotional narratives.

The shared Gemini module, integration testing and interactive dashboard provide a unified framework for exploring and presenting the project's results.