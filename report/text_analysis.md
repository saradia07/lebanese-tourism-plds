# Lebanese Tourism — Text Analysis

## 1. Project Information

- Project: PLDS Project 2
- Topic: Lebanese Tourism
- Platform: Instagram
- Student: Hala Serhan
- Responsibility: Text Analysis
- Approach: Multimodal AI and Large Language Models

## 2. Objective

The objective of the text analysis component is to
investigate social media reactions to tourism-related
content by analyzing Instagram comments using natural
language processing and Large Language Models (LLMs).

The analysis focuses on identifying positive, negative,
and neutral sentiments expressed in comments.

## 3. Data Collection

Instagram comments were collected using Python and
the Apify API.

A total of 833 comments were retrieved from selected
Instagram posts and reels.

The raw dataset was saved in:

data/raw/instagram_comments_complete.csv

## 4. Data Preprocessing

The preprocessing pipeline included:

- Checking for duplicate comments.
- Removing empty or unsuitable comments.
- Applying anonymization techniques.
- Screening comments for relevance.
- Preserving meaningful emojis and multilingual text.

Dataset progression:

| Stage | Number of Comments |
|---|---:|
| Raw comments | 833 |
| Cleaned comments | 820 |
| Approved comments | 552 |
| Rejected during review | 268 |

The final dataset used for sentiment analysis contained
552 approved comments.

## 5. Language Detection

A preliminary language detection method was implemented
using regular expressions and character patterns.

The distribution before relevance filtering was:

| Language Category | Comments |
|---|---:|
| Arabic | 485 |
| Other | 262 |
| Latin - needs review | 64 |
| Mixed | 5 |
| Possible Arabizi | 4 |
| Total | 820 |

The Other category included emoji-only reactions.
These categories represent preliminary language hints
rather than verified language classifications.

## 6. Large Language Model

Google Gemini was used for sentiment analysis.

- Model: Gemini 3.5 Flash-Lite
- Model ID: gemini-3.5-flash-lite
- API: Gemini API
- SDK: google-genai

API credentials were loaded from a private .env file
using python-dotenv.

The team's shared Gemini client was also tested
successfully with a text example.

## 7. Prompt Engineering

The model was instructed to classify comments into:

- Positive
- Negative
- Neutral

The prompt specifically considered Arabic, English,
Arabizi, Lebanese dialect, sarcasm, and emojis.

Comments were processed in batches of 20 to reduce
API requests.

Results were returned in JSON format and saved
incrementally to preserve progress during interruptions.

## 8. Sentiment Analysis Results

All 552 approved comments were successfully classified.

| Sentiment | Count | Percentage |
|---|---:|---:|
| Positive | 461 | 83.5% |
| Neutral | 60 | 10.9% |
| Negative | 31 | 5.6% |
| Total | 552 | 100% |

Positive sentiment was the dominant category among
the selected comments.

### Sentiment Distribution

![Pie Chart](../outputs/text/sentiment_pie.png)

### Sentiment Counts

![Bar Chart](../outputs/text/sentiment_bar.png)

## 9. Model Evaluation

An evaluation sample of 60 comments was selected,
including 20 comments from each Gemini-predicted
sentiment category.

The model predictions were hidden during the
reference-labeling stage.

Reference labels were prepared with AI assistance
and reviewed by the student.

### Evaluation Metrics

| Sentiment | Precision | Recall | F1-score |
|---|---:|---:|---:|
| Positive | 0.85 | 0.944 | 0.895 |
| Neutral | 0.85 | 0.680 | 0.756 |
| Negative | 0.75 | 0.882 | 0.811 |

- Matching classifications: 49/60
- Non-matching classifications: 11/60
- Sample accuracy: 81.67%
- Macro F1-score: 0.82

### Confusion Matrix

![Confusion Matrix](../outputs/text/confusion_matrix.png)

Positive sentiment achieved the highest F1-score.
Neutral sentiment was the most challenging category.

## 10. Tools and Libraries

- Python
- Visual Studio Code
- Git and GitHub
- Apify API
- Gemini API
- Pandas
- Google Gen AI SDK
- Python-dotenv
- Openpyxl
- XlsxWriter
- Matplotlib
- Regular Expressions

## 11. Limitations

- Instagram comments do not represent the entire
  population of tourists or social media users.
- API quotas limited the volume of collected data.
- Sarcasm, emojis, and informal dialect may cause
  classification errors.
- Language detection was preliminary.
- Some comments concern regional tourism or general
  reactions rather than Lebanon specifically.
- Anonymization reduces privacy risks but does not
  guarantee complete anonymity.
- The evaluation sample was balanced by predicted
  category and therefore does not reflect the natural
  sentiment distribution.
- AI-assisted reference labeling is not equivalent
  to an independent human evaluation.

## 12. Conclusion

The text analysis pipeline successfully processed
833 collected Instagram comments and classified
552 approved comments using Gemini 3.5 Flash-Lite.

The selected dataset showed predominantly positive
sentiment, representing 83.5% of analyzed comments.

The evaluation achieved a sample accuracy of 81.67%
and a macro F1-score of 0.82 against the reviewed
reference labels.

These findings demonstrate the potential of LLM-based
sentiment analysis for multilingual social media
content while highlighting the need for independent
validation and improved contextual understanding.
## Updated Text-Only Analysis

After excluding emoji-only and placeholder-only comments, 337 comments remained.

- Positive: 261 (77.45%)
- Neutral: 49 (14.54%)
- Negative: 27 (8.01%)
- Average estimated confidence: 93.6%
- PER: 8 mentions
- LOC: 82 mentions
- ORG: 17 mentions
- Total entity mentions: 107

The shared Gemini module was integrated successfully. NER used temperature 0, JSON validation and incremental saving. Three failed validation attempts were resolved through prompt refinement.

Confidence scores are model estimates, not measured accuracy. The earlier evaluation used AI-assisted, human-reviewed reference labels on the original dataset.

The minimum cleaned dataset requirement remains to be clarified.

![Sentiment Pie](../outputs/text/final_sentiment_pie.png)
![Sentiment Bar](../outputs/text/final_sentiment_bar.png)
![Entity Distribution](../outputs/text/entity_distribution.png)

AI assistance was used for coding, data review and documentation.

The final dataset retains all 337 selected text comments, including discussions of other countries. Therefore, the results should not be interpreted exclusively as opinions about tourism within Lebanon.

The submission dataset includes anonymized comment IDs, text, collection dates generalized to day-level, and anonymized collection-run groups. Original post IDs and like counts were not retained. Two potential private-name mentions were masked without changing sentiment labels or entity-category counts.
