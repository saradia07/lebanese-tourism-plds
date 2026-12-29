import json
from collections import Counter
from html import escape
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# =============================================
# PROJECT CONFIGURATION
# =============================================

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "outputs"

PURPLE = "#5B367D"
LAVENDER = "#9878B8"
LIGHT_PURPLE = "#F0EAF7"
BACKGROUND = "#FAF9FC"
DARK_TEXT = "#29243A"

POSITIVE = "#39856B"
NEGATIVE = "#C46474"
NEUTRAL = "#D5B16B"

st.set_page_config(
    page_title="Lebanese Tourism Analytics",
    page_icon="🇱🇧",
    layout="wide"
)


# =============================================
# CUSTOM DASHBOARD DESIGN
# =============================================

st.markdown("""
<style>

.stApp {
    background-color: #FAF9FC;
    color: #29243A;
}

[data-testid="stSidebar"] {
    background-color: #F0EAF7;
}

[data-testid="stMetric"] {
    background-color: #F0EAF7;
    border: 1px solid #E3D7F0;
    border-radius: 14px;
    padding: 18px;
}

[data-testid="stMetricValue"] {
    color: #5B367D;
    font-weight: 700;
}

[data-testid="stMetricLabel"] {
    color: #665773;
}

h1, h2, h3 {
    color: #5B367D;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 12px;
}

.stTabs [data-baseweb="tab"] {
    font-weight: 600;
    padding: 12px;
}

.stTabs [aria-selected="true"] {
    color: #5B367D;
}

.dashboard-header {
    background: linear-gradient(
        120deg, #432659, #79579D
    );
    color: white;
    border-radius: 18px;
    padding: 32px;
    margin-bottom: 24px;
}

.dashboard-header h1 {
    color: white;
    margin: 0;
}

.dashboard-header p {
    color: #F0EAF7;
    margin-top: 10px;
}

.dashboard-footer {
    text-align: center;
    color: #80728D;
    padding: 18px;
}

</style>
""", unsafe_allow_html=True)


# =============================================
# LOAD EXISTING RESULTS
# =============================================

text_df = pd.read_csv(
    OUTPUT / "text_results.csv"
)

speech_df = pd.read_csv(
    OUTPUT / "transcripts.csv"
)

bonus_df = pd.read_csv(
    OUTPUT / "transcript_analysis.csv"
)

image_results = json.loads(
    (OUTPUT / "image_objects.json").read_text(
        encoding="utf-8"
    )
)

integration = json.loads(
    (OUTPUT / "integration_report.json").read_text(
        encoding="utf-8"
    )
)

total_objects = sum(
    len(item["objects"]["objects"])
    for item in image_results
)

total_duration = speech_df["duration_s"].sum()

positive_percentage = (
    text_df["sentiment"].str.lower()
    .eq("positive").mean() * 100
)


# =============================================
# HELPER FUNCTIONS
# =============================================

def style_chart(fig):

    fig.update_layout(
        font=dict(
            color=DARK_TEXT,
            size=13
        ),
        paper_bgcolor=BACKGROUND,
        plot_bgcolor=BACKGROUND,
        title_font=dict(
            size=18,
            color=PURPLE
        ),
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=30
        ),
        legend_title_text=""
    )

    fig.update_xaxes(
        gridcolor="#E6DFEF"
    )

    fig.update_yaxes(
        gridcolor="#E6DFEF"
    )

    return fig


def sentiment_chart(df, title):

    counts = (
        df["sentiment"]
        .str.lower()
        .value_counts()
        .rename_axis("Sentiment")
        .reset_index(name="Count")
    )

    fig = px.pie(
        counts,
        names="Sentiment",
        values="Count",
        hole=0.52,
        title=title,
        color="Sentiment",
        color_discrete_map={
            "positive": POSITIVE,
            "negative": NEGATIVE,
            "neutral": NEUTRAL
        }
    )

    fig.update_traces(
        textinfo="percent",
        hovertemplate=(
            "%{label}<br>"
            "Count: %{value}<br>"
            "Percentage: %{percent}"
            "<extra></extra>"
        ),
        marker=dict(
            line=dict(
                color="white",
                width=2
            )
        )
    )

    return style_chart(fig)


def entity_counts(df):

    counts = Counter()

    for value in df["entities"]:

        if pd.isna(value):
            continue

        entities = json.loads(value)

        for entity in entities:
            counts[entity["type"]] += 1

    return pd.DataFrame(
        counts.items(),
        columns=["Entity Type", "Count"]
    )


def entity_chart(df, title):

    counts = entity_counts(df)

    fig = px.bar(
        counts,
        x="Entity Type",
        y="Count",
        text="Count",
        title=title,
        color="Entity Type",
        color_discrete_map={
            "LOC": PURPLE,
            "ORG": LAVENDER,
            "PER": "#CBB6DE"
        }
    )

    fig.update_layout(
        showlegend=False
    )

    fig.update_traces(
        textposition="outside"
    )

    fig.update_yaxes(
        rangemode="tozero"
    )

    return style_chart(fig)


def show_chart(fig, key):

    st.plotly_chart(
        fig,
        use_container_width=True,
        theme=None,
        key=key
    )


# =============================================
# SIDEBAR
# =============================================

st.sidebar.title("🇱🇧 Lebanese Tourism")

st.sidebar.markdown(
    "**Multimodal AI Analysis**"
)

st.sidebar.divider()

st.sidebar.subheader("Team Members")

st.sidebar.write("Sara Dia — Speech")
st.sidebar.write("Hala Serhan — Text")
st.sidebar.write("Celine Kalot — Image")

st.sidebar.divider()

st.sidebar.subheader("AI Model")

st.sidebar.code(
    "gemini-3.5-flash-lite"
)

st.sidebar.write(
    "Shared LLMClient temperature: 0"
)

st.sidebar.write(
    "Platform: Instagram"
)

st.sidebar.write(
    "Project: PLDS"
)

st.sidebar.divider()

st.sidebar.markdown(
    "[View GitHub Repository]"
    "(https://github.com/saradia07/"
    "lebanese-tourism-plds)"
)

st.sidebar.caption(
    "Dashboard developed by Sara Dia "
    "using the team's combined results."
)


# =============================================
# MAIN HEADER
# =============================================

st.markdown("""
<div class="dashboard-header">

<h1>Lebanese Tourism Analytics</h1>

<p>
Multimodal AI analysis of Instagram content
</p>

<p>
Text · Image · Speech
</p>

</div>
""", unsafe_allow_html=True)


overview, text_tab, image_tab, speech_tab, testing = st.tabs([
    "Overview",
    "Text Analysis",
    "Image Analysis",
    "Speech Analysis",
    "Integration Testing"
])


# =============================================
# TAB 1: PROJECT OVERVIEW
# =============================================

with overview:

    st.header("Project Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Comments Analyzed",
        len(text_df)
    )

    col2.metric(
        "Images Analyzed",
        len(image_results)
    )

    col3.metric(
        "Audio Recordings",
        len(speech_df)
    )

    col4, col5, col6 = st.columns(3)

    col4.metric(
        "Objects Detected",
        total_objects
    )

    col5.metric(
        "Positive Comments",
        f"{positive_percentage:.2f}%"
    )

    col6.metric(
        "Audio Duration",
        f"{total_duration:.2f} s"
    )

    st.divider()

    left, right = st.columns(2)

    with left:

        show_chart(
            sentiment_chart(
                text_df,
                "Instagram Comment Sentiment"
            ),
            "overview_text_sentiment"
        )

        st.caption(
            f"Based on {len(text_df)} "
            "final Instagram comments."
        )

    with right:

        show_chart(
            sentiment_chart(
                bonus_df,
                "Speech Transcript Sentiment"
            ),
            "overview_speech_sentiment"
        )

        st.caption(
            f"Based on {len(bonus_df)} "
            "tourism reel transcripts."
        )

    st.divider()

    st.subheader("Project Findings")

    st.markdown("""
- Instagram comments were predominantly positive.
- Lebanese tourism locations were frequently mentioned.
- Buildings, natural scenery and tourism-related
  objects appeared in the analyzed images.
- All five selected speech recordings were transcribed
  and subsequently analyzed for sentiment and named
  entities.
""")

    if integration.get(
        "saved_results_validation"
    ) == "Passed":

        st.success(
            "All saved-result integration checks "
            "passed successfully."
        )


# =============================================
# TAB 2: TEXT ANALYSIS
# =============================================

with text_tab:

    st.header("Text Analysis — Hala Serhan")

    text_entities = entity_counts(text_df)

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Final Comments",
        len(text_df)
    )

    col2.metric(
        "Positive Sentiment",
        f"{positive_percentage:.2f}%"
    )

    col3.metric(
        "Named Entity Mentions",
        int(text_entities["Count"].sum())
    )

    st.subheader("Data Collection and Filtering")

    funnel = pd.DataFrame({
        "Stage": [
            "Raw Collection",
            "Initial Cleaning",
            "Approved Comments",
            "Final Dataset"
        ],
        "Comments": [
            833,
            820,
            552,
            337
        ]
    })

    fig = px.funnel(
        funnel,
        x="Comments",
        y="Stage",
        color_discrete_sequence=[PURPLE]
    )

    show_chart(
        style_chart(fig),
        "text_funnel"
    )

    st.caption(
        "Collection and filtering counts "
        "reported by the text analysis team member."
    )

    left, right = st.columns(2)

    with left:

        show_chart(
            sentiment_chart(
                text_df,
                "Sentiment Distribution"
            ),
            "text_sentiment"
        )

    with right:

        show_chart(
            entity_chart(
                text_df,
                "Named Entity Distribution"
            ),
            "text_entities"
        )

    st.caption(
        "Entity counts represent model-generated "
        "mentions, not necessarily unique or "
        "manually verified entities."
    )

    st.divider()

    st.subheader("Explore Comments")

    left, right = st.columns(2)

    with left:

        sentiment_filter = st.selectbox(
            "Filter by sentiment",
            [
                "All",
                "Positive",
                "Negative",
                "Neutral"
            ]
        )

    with right:

        search = st.text_input(
            "Search comments"
        )

    filtered = text_df.copy()

    if sentiment_filter != "All":

        filtered = filtered[
            filtered["sentiment"].str.lower()
            == sentiment_filter.lower()
        ]

    if search:

        filtered = filtered[
            filtered["text"].str.contains(
                search,
                case=False,
                na=False,
                regex=False
            )
        ]

    st.write(
        f"Displaying {len(filtered)} comments"
    )

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    st.download_button(
        "Download Filtered Results",
        data=filtered.to_csv(
            index=False
        ).encode("utf-8-sig"),
        file_name="filtered_text_results.csv",
        mime="text/csv"
    )

    st.divider()

    st.subheader("Top Named Entities")

    top_entities_file = (
        OUTPUT / "text/top_entities.csv"
    )

    if top_entities_file.exists():

        st.dataframe(
            pd.read_csv(top_entities_file),
            use_container_width=True,
            hide_index=True
        )

    st.subheader("Evaluation Metrics")

    evaluation_file = (
        OUTPUT / "text/evaluation_metrics.csv"
    )

    if evaluation_file.exists():

        st.dataframe(
            pd.read_csv(evaluation_file),
            use_container_width=True,
            hide_index=True
        )

    confusion_matrix = (
        OUTPUT / "text/confusion_matrix.png"
    )

    if confusion_matrix.exists():

        st.image(
            str(confusion_matrix),
            caption="Sentiment Confusion Matrix"
        )


# =============================================
# TAB 3: IMAGE ANALYSIS
# =============================================

with image_tab:

    st.header("Image Analysis — Celine Kalot")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Images Analyzed",
        len(image_results)
    )

    col2.metric(
        "Objects Detected",
        total_objects
    )

    col3.metric(
        "Average Objects per Image",
        round(
            total_objects / len(image_results),
            2
        ) if image_results else 0
    )

    st.subheader("Object Detection Statistics")

    image_counts = pd.DataFrame([
        {
            "Image": f"Image {index}",
            "Objects": len(
                item["objects"]["objects"]
            )
        }
        for index, item in enumerate(
            image_results, 1
        )
    ])

    fig = px.bar(
        image_counts,
        x="Image",
        y="Objects",
        text="Objects",
        color_discrete_sequence=[PURPLE]
    )

    fig.update_yaxes(dtick=1)

    fig.update_traces(
        textposition="outside"
    )

    show_chart(
        style_chart(fig),
        "image_counts"
    )

    st.subheader("Top Object Frequencies")

    frequency_file = (
        OUTPUT / "tables/object_frequency.csv"
    )

    if frequency_file.exists():

        frequency = pd.read_csv(
            frequency_file
        )

        top_objects = frequency.nlargest(
            12, "frequency"
        ).sort_values("frequency")

        fig = px.bar(
            top_objects,
            x="frequency",
            y="object_label",
            orientation="h",
            text="frequency",
            labels={
                "frequency": "Frequency",
                "object_label": "Object"
            },
            color_discrete_sequence=[PURPLE]
        )

        fig.update_xaxes(dtick=1)

        fig.update_layout(
            height=450
        )

        show_chart(
            style_chart(fig),
            "object_frequency"
        )

        st.caption(
            "Object labels are shown as recorded "
            "in the original analysis."
        )

        with st.expander(
            "View complete object frequency table"
        ):

            st.dataframe(
                frequency,
                use_container_width=True,
                hide_index=True
            )

    st.divider()

    st.subheader("Interactive Image Gallery")

    image_options = {
        f"Image {index}": item
        for index, item in enumerate(
            image_results, 1
        )
    }

    selected_image = st.selectbox(
        "Select an image",
        list(image_options.keys())
    )

    item = image_options[selected_image]

    filename = item["filename"]

    original = (
        ROOT / "data/images/filtered"
        / filename
    )

    annotated = (
        OUTPUT / "annotated"
        / filename
    )

    left, right = st.columns(2)

    with left:

        st.markdown("**Original Image**")

        if original.exists():

            st.image(
                str(original),
                use_container_width=True
            )

        else:

            st.info(
                "Original image unavailable."
            )

    with right:

        st.markdown("**Annotated Image**")

        if annotated.exists():

            st.image(
                str(annotated),
                use_container_width=True
            )

        else:

            st.info(
                "Annotated image unavailable."
            )

    st.caption(filename)

    st.subheader(
        "Detected Objects and Attributes"
    )

    objects = item["objects"]["objects"]

    object_table = pd.DataFrame([
        {
            "Object": obj.get("label", ""),
            "Confidence": obj.get(
                "confidence", ""
            ),
            "Color": obj.get("color", ""),
            "Size": obj.get("size", ""),
            "Position": obj.get("position", "")
        }
        for obj in objects
    ])

    st.dataframe(
        object_table,
        use_container_width=True,
        hide_index=True
    )

    st.caption(
        "Object confidence scores and attributes "
        "are model-generated estimates."
    )

    with st.expander(
        "View complete JSON and bounding boxes"
    ):

        st.json(objects)


# =============================================
# TAB 4: SPEECH ANALYSIS
# =============================================

with speech_tab:

    st.header("Speech Analysis — Sara Dia")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Transcribed Recordings",
        len(speech_df)
    )

    col2.metric(
        "Total Audio Duration",
        f"{total_duration:.2f} s"
    )

    col3.metric(
        "Average Batch Processing Time",
        f"{speech_df['processing_time_s'].mean():.2f} s"
    )

    fig = px.bar(
        speech_df,
        x="track_id",
        y="duration_s",
        text="duration_s",
        title="Audio Duration per Reel",
        labels={
            "track_id": "Reel",
            "duration_s": "Duration (seconds)"
        },
        color_discrete_sequence=[PURPLE]
    )

    fig.update_traces(
        textposition="outside",
        texttemplate="%{text:.2f}"
    )

    show_chart(
        style_chart(fig),
        "speech_duration"
    )

    fig = px.bar(
        speech_df,
        x="track_id",
        y="processing_time_s",
        text="processing_time_s",
        title="Processing Time per Reel",
        labels={
            "track_id": "Reel",
            "processing_time_s": "Time (seconds)"
        },
        color_discrete_sequence=[LAVENDER]
    )

    fig.update_traces(
        textposition="outside",
        texttemplate="%{text:.2f}"
    )

    show_chart(
        style_chart(fig),
        "speech_time"
    )

    st.info(
        "Reel 01 used a cached response, "
        "which significantly reduced its "
        "processing time. Batch times include "
        "cache retrieval and retries where applicable."
    )

    st.subheader("Transcription Statistics")

    st.dataframe(
        speech_df,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader(
        "Interactive Transcript Viewer"
    )

    selected_reel = st.selectbox(
        "Select a reel",
        speech_df["track_id"].tolist()
    )

    transcript = (
        OUTPUT / "transcripts"
        / f"{selected_reel}.txt"
    )

    if transcript.exists():

        transcript_text = transcript.read_text(
            encoding="utf-8"
        )

        st.markdown(
            "**Generated Transcript**"
        )

        st.markdown(
            f"""
            <div dir="rtl" style="
                text-align: right;
                font-size: 18px;
                line-height: 2.1;
                padding: 24px;
                border: 1px solid #DCCDEB;
                border-radius: 14px;
                background-color: #F0EAF7;
                color: #29243A;
                white-space: pre-wrap;
            ">{escape(transcript_text)}</div>
            """,
            unsafe_allow_html=True
        )

        st.download_button(
            "Download Transcript",
            data=transcript_text,
            file_name=f"{selected_reel}.txt",
            mime="text/plain"
        )

    st.divider()

    st.subheader("Qualitative Quality Review")

    st.markdown("""
- Lebanese Arabic was detected in all five recordings.
- Some Arabic words were transcribed incorrectly.
- English words were occasionally transliterated
  using Arabic letters.
- The overall meaning generally remained understandable.
- Quantitative WER and CER were not calculated.
""")

    st.divider()

    st.header(
        "Bonus: Transcript Sentiment and NER"
    )

    bonus_entities = entity_counts(
        bonus_df
    )

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Analyzed Transcripts",
        len(bonus_df)
    )

    col2.metric(
        "Positive Transcripts",
        f"{bonus_df['sentiment'].str.lower().eq('positive').mean():.0%}"
    )

    col3.metric(
        "Entity Mentions",
        int(bonus_entities["Count"].sum())
    )

    left, right = st.columns(2)

    with left:

        show_chart(
            sentiment_chart(
                bonus_df,
                "Transcript Sentiment"
            ),
            "bonus_sentiment"
        )

    with right:

        show_chart(
            entity_chart(
                bonus_df,
                "Transcript Named Entities"
            ),
            "bonus_entities"
        )

    st.caption(
        "Entity counts represent raw model-generated "
        "mentions and may contain repeated entities "
        "or misclassifications."
    )

    selected_result = bonus_df[
        bonus_df["track_id"]
        == selected_reel
    ]

    if not selected_result.empty:

        result = selected_result.iloc[0]

        st.subheader(
            f"Analysis Results — {selected_reel}"
        )

        col1, col2 = st.columns(2)

        col1.metric(
            "Predicted Sentiment",
            str(result["sentiment"]).title()
        )

        col2.metric(
            "Model Confidence Score",
            f"{result['sentiment_score']:.2%}"
        )

        st.caption(
            "Model-reported confidence is not "
            "measured classification accuracy."
        )

        st.subheader(
            "Extracted Named Entities"
        )

        entities = json.loads(
            result["entities"]
        )

        if entities:

            st.dataframe(
                pd.DataFrame(entities),
                use_container_width=True,
                hide_index=True
            )

        else:

            st.info(
                "No named entities identified."
            )


# =============================================
# TAB 5: INTEGRATION TESTING
# =============================================

with testing:

    st.header(
        "System Integration and Validation"
    )

    tests = integration.get(
        "live_component_tests", {}
    )

    if isinstance(tests, dict):

        passed_tests = sum(
            result == "Passed"
            for result in tests.values()
        )

        total_tests = len(tests)

    else:

        passed_tests = 0
        total_tests = 0

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Modalities",
        3
    )

    col2.metric(
        "Live Tests Passed",
        f"{passed_tests}/{total_tests}"
    )

    col3.metric(
        "Saved Results",
        integration.get(
            "saved_results_validation",
            "Unknown"
        )
    )

    st.divider()

    st.subheader("Saved Results Validation")

    validation_table = []

    for component, label in [
        ("text_analysis", "Text Analysis"),
        ("image_analysis", "Image Analysis"),
        ("speech_analysis", "Speech Analysis"),
        ("bonus_analysis", "Bonus Analysis")
    ]:

        details = integration.get(
            component, {}
        )

        validation_table.append({
            "Component": label,
            "Member": details.get("member", ""),
            "Status": details.get(
                "status", "Unknown"
            )
        })

    st.dataframe(
        pd.DataFrame(validation_table),
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Live Component Tests")

    if isinstance(tests, dict):

        test_labels = {
            "text_sentiment":
                "Text Sentiment Analysis",
            "text_ner":
                "Text Named Entity Recognition",
            "image_analysis":
                "Image Analysis",
            "speech_analysis":
                "Speech Transcription"
        }

        for name, result in tests.items():

            label = test_labels.get(
                name, name
            )

            if result == "Passed":

                st.success(
                    f"✓ {label}: Passed"
                )

            else:

                st.warning(
                    f"{label}: {result}"
                )

    else:

        st.info(str(tests))

    st.caption(
        "Live integration tests were conducted "
        "on representative samples. The complete "
        "datasets were not reprocessed."
    )

    with st.expander(
        "View Consolidated Integration Report"
    ):

        st.json(integration)

    st.download_button(
        "Download Integration Report",
        data=json.dumps(
            integration,
            indent=4,
            ensure_ascii=False
        ),
        file_name="integration_report.json",
        mime="application/json"
    )


# =============================================
# FOOTER
# =============================================

st.divider()

st.markdown("""
<div class="dashboard-footer">

<b>PLDS Project — Lebanese Tourism</b>

<p>
Sara Dia · Hala Serhan · Celine Kalot
</p>

<p>
Multimodal AI Analysis | Interactive Dashboard
</p>

</div>
""", unsafe_allow_html=True)