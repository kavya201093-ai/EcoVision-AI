
import streamlit as st
import pandas as pd

from PIL import Image
from pathlib import Path
from datetime import datetime

from predict import predict_image
from condition_analyzer import analyze_condition
from smart_recommendations import get_smart_recommendations


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="EcoVision AI | Smart Waste Intelligence",
    page_icon="♻️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# 2. PROJECT PATHS
# ==========================================

PROJECT_DIR = Path(__file__).resolve().parent.parent

CSS_FILE = PROJECT_DIR / "assets" / "style.css"

HISTORY_DIR = PROJECT_DIR / "history"
HISTORY_FILE = HISTORY_DIR / "prediction_history.csv"

HISTORY_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# 3. LOAD CSS
# ==========================================

if CSS_FILE.exists():
    with open(CSS_FILE, "r", encoding="utf-8") as file:
        st.markdown(
            f"<style>{file.read()}</style>",
            unsafe_allow_html=True
        )


# ==========================================
# 4. CONSTANTS
# ==========================================

CATEGORIES = [
    "cardboard",
    "glass",
    "metal",
    "paper",
    "plastic",
    "trash"
]

HISTORY_COLUMNS = [
    "Date",
    "Time",
    "Category",
    "Confidence"
]


# ==========================================
# 5. HISTORY FUNCTIONS
# ==========================================

def load_history():

    if HISTORY_FILE.exists():

        try:
            data = pd.read_csv(HISTORY_FILE)

            for column in HISTORY_COLUMNS:
                if column not in data.columns:
                    data[column] = None

            return data[HISTORY_COLUMNS]

        except Exception:
            return pd.DataFrame(columns=HISTORY_COLUMNS)

    return pd.DataFrame(columns=HISTORY_COLUMNS)


def save_prediction(category, confidence):

    now = datetime.now()

    record = pd.DataFrame([{
        "Date": now.strftime("%Y-%m-%d"),
        "Time": now.strftime("%H:%M:%S"),
        "Category": category.title(),
        "Confidence": confidence
    }])

    data = load_history()

    data = pd.concat(
        [data, record],
        ignore_index=True
    )

    data.to_csv(HISTORY_FILE, index=False)


# ==========================================
# 6. DASHBOARD DATA
# ==========================================

history = load_history()

total_predictions = len(history)

if total_predictions > 0:

    average_confidence = history["Confidence"].mean()

    most_detected = (
        history["Category"].value_counts().idxmax()
    )

else:

    average_confidence = 0
    most_detected = "None"


# ==========================================
# 7. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("# ♻️ EcoVision AI")

    st.caption("AI-Powered Waste Identification System")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "AI Scanner",
            "Analytics",
            "History",
            "About"
        ]
    )

    st.divider()

    st.markdown("### SYSTEM STATUS")

    st.success("System Online")

    st.caption("Classification Model: MobileNetV2")

    st.caption("Waste Categories: 6")

    st.divider()

    st.caption("EcoVision AI | 2026")


# ==========================================
# 8. OVERVIEW PAGE
# ==========================================

if page == "Overview":

    # PREMIUM HERO HEADER

    st.markdown("""
<div style="
padding: 38px 35px;
border-radius: 18px;
background: radial-gradient(ellipse at 90% 10%, rgba(0,214,160,0.17), transparent 42%),
linear-gradient(120deg, #101c23, #0a1118 65%, #10251f);
border: 1px solid rgba(0,214,160,0.28);
box-shadow: 0 10px 35px rgba(0,0,0,0.25);
">

<div style="
color: #00d6a0;
font-size: 12px;
font-weight: 700;
letter-spacing: 3px;
margin-bottom: 14px;
">
INTELLIGENT WASTE MANAGEMENT PLATFORM
</div>

<div style="
color: white;
font-size: 46px;
font-weight: 800;
letter-spacing: -1px;
margin-bottom: 16px;
">
♻️ EcoVision AI
</div>

<div style="
width: 72px;
height: 4px;
background: linear-gradient(90deg, #00d6a0, #00c6d7);
border-radius: 10px;
margin-bottom: 20px;
"></div>

<div style="
color: #c5d4d8;
font-size: 16px;
line-height: 1.8;
max-width: 780px;
margin-bottom: 22px;
">
Harnessing artificial intelligence and computer vision
to identify waste materials, uncover reuse opportunities,
and guide smarter recycling and disposal decisions
for a cleaner, more sustainable future.
</div>

<div style="
display: inline-block;
padding: 8px 14px;
border-radius: 30px;
background: rgba(0,214,160,0.09);
border: 1px solid rgba(0,214,160,0.25);
color: #00d6a0;
font-size: 12px;
font-weight: 600;
letter-spacing: 0.7px;
">
AI-POWERED IDENTIFICATION • SMART SEGREGATION
</div>

</div>
""", unsafe_allow_html=True)

    st.divider()

    # DASHBOARD METRICS

    metric1, metric2, metric3 = st.columns(3)

    with metric1:
        st.metric(
            "Total Predictions",
            total_predictions
        )

    with metric2:
        st.metric(
            "Average Confidence",
            f"{average_confidence:.2f}%"
        )

    with metric3:
        st.metric(
            "Most Detected Waste",
            most_detected
        )

    st.divider()

    # WASTE CATEGORIES

    st.subheader("Waste Categories")

    category_columns = st.columns(3)

    category_icons = {
        "cardboard": "📦",
        "glass": "🍾",
        "metal": "🔩",
        "paper": "📄",
        "plastic": "🧴",
        "trash": "🗑️"
    }

    for index, category in enumerate(CATEGORIES):

        with category_columns[index % 3]:

            st.markdown(
                f"### {category_icons[category]} "
                f"{category.title()}"
            )

    st.divider()

    # RECENT ACTIVITY

    st.subheader("Recent Activity")

    if not history.empty:

        st.dataframe(
            history.tail(5).iloc[::-1],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No predictions yet. Visit AI Scanner "
            "to analyse your first waste image."
        )


# ==========================================
# 9. AI SCANNER PAGE
# ==========================================

elif page == "AI Scanner":

    st.markdown("# 🔍 AI Waste Scanner")

    st.write(
        "Upload a waste image and let EcoVision AI "
        "identify its category."
    )

    st.divider()

    uploaded_file = st.file_uploader(
        "Upload Waste Image",
        type=["jpg", "jpeg", "png", "jfif"],
        help="Upload a clear image of the waste item."
    )

    if uploaded_file is not None:

        try:

            image = Image.open(uploaded_file).convert("RGB")

            st.image(
                image,
                caption="Uploaded Waste Image",
                width=400
            )

            if st.button(
                "♻️ Identify Waste",
                use_container_width=True
            ):

                with st.spinner("AI is analysing your image..."):

                    try:

                        result = predict_image(image)

                        condition_result = analyze_condition(image)

                        category = result["category"].lower().strip()

                        confidence = float(result["confidence"])

                        if category not in CATEGORIES:
                            raise ValueError(
                                f"Unexpected category: {category}"
                            )

                        save_prediction(category, confidence)

                        st.session_state["last_result"] = {
                            "category": category,
                            "confidence": confidence
                        }

                        st.session_state["last_probabilities"] = (
                            result.get("probabilities", {})
                        )

                        st.session_state["last_condition"] = (
                            condition_result
                        )

                        st.success(
                            "Waste identification completed!"
                        )

                    except Exception as error:

                        st.error(
                            f"Prediction failed: {error}"
                        )

        except Exception as error:

            st.error(
                f"Unable to open image: {error}"
            )

    # DISPLAY RESULTS

    if "last_result" in st.session_state:

        result = st.session_state["last_result"]

        category = result["category"]

        confidence = result["confidence"]

        st.divider()

        st.subheader("AI Prediction Result")

        result_col1, result_col2 = st.columns(2)

        with result_col1:

            st.metric(
                "Predicted Category",
                category.title()
            )

        with result_col2:

            st.metric(
                "Model Confidence",
                f"{confidence:.2f}%"
            )

        if confidence < 60:

            st.warning(
                "The model has relatively low confidence. "
                "Please verify the prediction manually."
            )

        else:

            st.success(
                "The model has returned a higher-confidence prediction."
            )

        # CONDITION ANALYSIS

        condition_result = st.session_state.get(
            "last_condition",
            {}
        )

        st.divider()

        st.subheader("Waste Condition Analysis")

        st.write("**Visual observations:**")

        for observation in condition_result.get("observations", []):

            st.write("•", observation)

        if condition_result.get("limitation"):

            st.caption(condition_result["limitation"])

        # SMART RECOMMENDATIONS

        st.divider()

        st.subheader("Smart Disposal Recommendations")

        st.write(
            "Select the observed condition of the waste item "
            "to receive suitable reuse and disposal guidance."
        )

        item_condition = st.selectbox(
            "Observed item condition",
            [
                "Condition uncertain",
                "Clean and dry",
                "Wet or food/oil-soiled"
            ],
            key="waste_condition"
        )

        recommendations = get_smart_recommendations(
            category,
            item_condition
        )

        recommendation_col1, recommendation_col2 = st.columns(2)

        with recommendation_col1:

            st.markdown("### ♻️ Reuse Ideas")

            st.write(recommendations["reusable"])

        with recommendation_col2:

            st.markdown("### 🔄 Recycling Guidance")

            st.write(recommendations["recyclable"])

        st.markdown("### 🗑️ Disposal Guidance")

        st.write(recommendations["damaged"])

        st.caption(
            "Recommendations combine AI waste classification "
            "with user-selected condition information. "
            "Condition is not automatically verified by the "
            "image-analysis function. Follow local recycling rules."
        )

        # CONFIDENCE BREAKDOWN

        probabilities = st.session_state.get(
            "last_probabilities",
            {}
        )

        if isinstance(probabilities, dict) and probabilities:

            st.divider()

            st.subheader("Category Confidence Breakdown")

            probability_df = pd.DataFrame({
                "Category": list(probabilities.keys()),
                "Confidence": list(probabilities.values())
            })

            probability_df = probability_df.set_index("Category")

            st.bar_chart(probability_df)

    else:

        st.info(
            "Upload a waste image and click Identify Waste "
            "to view predictions and smart recommendations."
        )


# ==========================================
# 10. ANALYTICS PAGE
# ==========================================

elif page == "Analytics":

    st.markdown("# 📊 Waste Analytics")

    st.write(
        "Explore the waste identification data "
        "generated by EcoVision AI."
    )

    st.divider()

    if not history.empty:

        analytics_col1, analytics_col2 = st.columns(2)

        with analytics_col1:

            st.metric(
                "Total Analysed Items",
                len(history)
            )

        with analytics_col2:

            st.metric(
                "Average Model Confidence",
                f"{history['Confidence'].mean():.2f}%"
            )

        st.divider()

        st.subheader("Waste Category Distribution")

        category_counts = history["Category"].value_counts()

        st.bar_chart(category_counts)

        st.divider()

        st.subheader("Prediction Confidence")

        st.line_chart(
            history[["Confidence"]].reset_index(drop=True)
        )

        st.divider()

        st.subheader("Category Statistics")

        statistics = (
            history.groupby("Category")
            .agg(
                Total_Predictions=("Category", "count"),
                Average_Confidence=("Confidence", "mean")
            )
            .reset_index()
        )

        statistics["Average_Confidence"] = (
            statistics["Average_Confidence"].round(2)
        )

        st.dataframe(
            statistics,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "Analytics will appear after your first prediction."
        )


# ==========================================
# 11. HISTORY PAGE
# ==========================================

elif page == "History":

    st.markdown("# 🕘 Prediction History")

    st.write(
        "View and download previous waste identification records."
    )

    st.divider()

    if not history.empty:

        search_query = st.text_input(
            "Search by waste category",
            placeholder="Example: Paper, Plastic, Glass"
        )

        filtered_history = history.copy()

        if search_query:

            filtered_history = filtered_history[
                filtered_history["Category"].str.contains(
                    search_query,
                    case=False,
                    na=False
                )
            ]

        st.metric(
            "Total Records",
            len(filtered_history)
        )

        st.dataframe(
            filtered_history.iloc[::-1],
            use_container_width=True,
            hide_index=True
        )

        csv_data = filtered_history.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="⬇️ Download History as CSV",
            data=csv_data,
            file_name="ecovision_prediction_history.csv",
            mime="text/csv",
            use_container_width=True
        )

    else:

        st.info("No prediction history is available yet.")


# ==========================================
# 12. ABOUT PAGE
# ==========================================

elif page == "About":

    st.markdown("# 🌍 About EcoVision AI")

    st.write(
        "EcoVision AI is an AI-powered waste identification "
        "prototype designed to support responsible waste "
        "segregation and environmental awareness."
    )

    st.divider()

    st.subheader("Our Mission")

    st.write(
        "Our mission is to make waste identification easier "
        "and encourage better decisions about reuse, recycling "
        "and disposal."
    )

    st.divider()

    st.subheader("Technology Stack")

    technology_col1, technology_col2 = st.columns(2)

    with technology_col1:

        st.markdown("### 🧠 Artificial Intelligence")

        st.write("- Python")
        st.write("- PyTorch")
        st.write("- MobileNetV2")
        st.write("- Computer Vision")

    with technology_col2:

        st.markdown("### 💻 Application")

        st.write("- Streamlit")
        st.write("- Pandas")
        st.write("- NumPy")
        st.write("- Pillow")

    st.divider()

    st.subheader("Waste Categories")

    st.write(
        "Cardboard • Glass • Metal • Paper • Plastic • Trash"
    )

    st.divider()

    st.subheader("Project Information")

    st.write(
        "EcoVision AI is an educational prototype. "
        "Its predictions and recommendations should be "
        "verified before making real waste-management decisions."
    )

    st.caption(
        "Built for the A.I. Innovators Challenge | 2026"
    )
