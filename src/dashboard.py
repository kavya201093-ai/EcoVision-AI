
import streamlit as st
import pandas as pd
from condition_analyzer import analyze_condition
from PIL import Image
from pathlib import Path
from datetime import datetime
from predict import predict_image

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="EcoVision AI | Intelligent Waste Management",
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

HISTORY_DIR.mkdir(exist_ok=True)

# ==========================================
# 3. LOAD CSS
# ==========================================

if CSS_FILE.exists():
    with open(CSS_FILE, "r", encoding="utf-8") as file:
        css = file.read()

    st.markdown(
        f"<style>{css}</style>",
        unsafe_allow_html=True
    )
else:
    st.warning("CSS file not found. Please check assets/style.css.")

# ==========================================
# 4. WASTE RECOMMENDATIONS
# ==========================================


recommendations = {
    "cardboard": {
        "reusable": "This cardboard appears suitable for reuse. Consider turning it into storage organisers, craft models, packaging material or DIY projects. Keep it dry and reuse it before recycling.",
        "recyclable": "Flatten the cardboard, remove non-paper materials such as plastic tape where practical, and send it to a paper or cardboard recycling collection facility.",
        "damaged": "If the cardboard is heavily wet, greasy or food-contaminated, it may not be accepted for recycling. Separate it from clean cardboard and follow local waste collection guidelines."
    },

    "glass": {
        "reusable": "If the glass container is intact, consider reusing it as a storage jar, vase or decorative container after proper cleaning.",
        "recyclable": "Keep glass separate from general waste. Check whether your local facility accepts the particular glass type and colour.",
        "damaged": "Damaged glass requires careful handling. Do not attempt to reuse broken pieces. Follow local guidance for safe glass disposal."
    },

    "metal": {
        "reusable": "If the metal item is in usable condition, consider repurposing it for storage, household organisation or a creative DIY project.",
        "recyclable": "Separate the metal item from mixed waste and check whether a local scrap dealer or recycling facility accepts that type of metal.",
        "damaged": "If the metal item is heavily rusted, damaged or has sharp edges, handle it carefully and check local collection requirements before disposal."
    },

    "paper": {
        "reusable": "This paper may be useful for creative reuse. Consider making greeting cards, paper crafts, bookmarks, decorations or rough notebooks. You can also use its blank side for notes.",
        "recyclable": "Keep the paper clean and dry. Remove non-paper materials where practical, bundle it together and send it to an appropriate paper recycling collection facility.",
        "damaged": "If the paper is wet, greasy or heavily contaminated, it may not be suitable for conventional paper recycling. Separate it from clean paper and follow local waste management guidance."
    },

    "plastic": {
        "reusable": "If the plastic item is clean and in good condition, consider reusing it for storage or organisation. Avoid reusing containers for food unless they are designed for that purpose.",
        "recyclable": "Check the plastic identification code and local recycling rules. Clean and separate accepted plastic items before sending them to a recycling facility.",
        "damaged": "Heavily contaminated or damaged plastic may not be accepted by local recycling facilities. Separate it and follow local waste disposal guidelines."
    },

    "trash": {
        "reusable": "Check whether any part of the item can be safely repurposed before disposal. Avoid reusing materials that are contaminated or unsuitable for their intended purpose.",
        "recyclable": "Some items classified as general waste may contain recyclable components. Separate materials where practical and check local recycling rules.",
        "damaged": "If the item is unusable or contaminated, place it in the appropriate waste stream according to local waste management guidelines."
    }
}

CATEGORIES = [
    "cardboard",
    "glass",
    "metal",
    "paper",
    "plastic",
    "trash"
]

# ==========================================
# 5. HISTORY FUNCTIONS
# ==========================================

def load_history():

    if HISTORY_FILE.exists():
        try:
            return pd.read_csv(HISTORY_FILE)
        except pd.errors.EmptyDataError:
            pass

    return pd.DataFrame(
        columns=["Date and Time", "Category", "Confidence"]
    )


def save_prediction(category, confidence):

    new_record = pd.DataFrame([{
        "Date and Time": datetime.now().strftime(
            "%d-%m-%Y %I:%M:%S %p"
        ),
        "Category": category,
        "Confidence": confidence
    }])

    history = load_history()

    history = pd.concat(
        [history, new_record],
        ignore_index=True
    )

    history.to_csv(HISTORY_FILE, index=False)


# ==========================================
# 6. SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("# ♻️ EcoVision AI")

    st.caption("INTELLIGENT WASTE MANAGEMENT")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "AI Scanner",
            "Analytics",
            "History",
            "About"
        ],
        label_visibility="visible"
    )

    st.divider()

    st.markdown("### SYSTEM STATUS")

    st.success("Application Online")

    st.caption("AI Model: MobileNetV2")

    st.caption("Version 1.0 | 2026")


# ==========================================
# 7. LOAD CURRENT HISTORY
# ==========================================

history = load_history()

total_predictions = len(history)

# ==========================================
# 8. OVERVIEW PAGE
# ==========================================

if page == "Overview":

    st.markdown("# ♻️ EcoVision AI")

    st.subheader("Intelligent Waste Classification Dashboard")

    st.write(
        "Transforming waste identification through "
        "artificial intelligence and computer vision."
    )

    st.divider()

    # Statistics

    if total_predictions > 0:

        average_confidence = history["Confidence"].mean()

        most_detected = (
            history["Category"]
            .value_counts()
            .idxmax()
            .title()
        )

    else:

        average_confidence = 0
        most_detected = "—"

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Total Predictions",
            total_predictions
        )

    with col2:
        st.metric(
            "Average Confidence",
            f"{average_confidence:.1f}%"
        )

    with col3:
        st.metric(
            "Most Detected Waste",
            most_detected
        )

    st.divider()

    # Categories

    st.subheader("Supported Waste Categories")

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

            st.success(
                f"{category_icons[category]}  "
                f"{category.title()}"
            )

    st.divider()

    # Recent activity

    st.subheader("Recent Activity")

    if not history.empty:

        st.dataframe(
            history.tail(5).iloc[::-1],
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No predictions yet. Open AI Scanner "
            "to make your first prediction."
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

                    st.subheader("Waste Condition Analysis")

                    st.write("**Visual observations:**")

                    for observation in condition_result["observations"]:
                        st.write("•", observation)

                    st.caption(condition_result["limitation"])

                    category = result["category"].lower()
                    confidence = float(result["confidence"])

                    save_prediction(category, confidence)

                    st.session_state["last_result"] = {
                        "category": category,
                        "confidence": confidence
                    }

                    st.session_state["last_probabilities"] = (
                        result.get("probabilities", {})
                    )

                    st.success("Waste identification completed!")

                except Exception as error:

                    st.error(
                        f"Prediction failed: {error}"
                    )

    # Display prediction result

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

        st.subheader("Smart Disposal Recommendations")

        category_recommendations = recommendations.get(category, {})

        if category_recommendations:

            st.markdown("### ♻️ Reuse Ideas")
            st.write(category_recommendations["reusable"])

            st.markdown("### 🔄 Recycling Guidance")
            st.write(category_recommendations["recyclable"])

            st.markdown("### 🗑️ Disposal Guidance")
            st.write(category_recommendations["damaged"])

        else:
            st.info("Check local waste disposal guidelines.")

        probabilities = st.session_state.get(
            "last_probabilities", {}
        )

        if isinstance(probabilities, dict) and probabilities:

            st.subheader("Category Confidence Breakdown")

            probability_df = pd.DataFrame({
                "Category": list(probabilities.keys()),
                "Confidence": list(probabilities.values())
            })

            probability_df = probability_df.set_index("Category")

            st.bar_chart(probability_df)

        st.caption(
            "Predictions are AI-generated suggestions, "
            "not guarantees of correct classification."
        )


# ==========================================
# 10. ANALYTICS PAGE
# ==========================================

elif page == "Analytics":

    st.markdown("# 📊 Waste Analytics")

    st.write(
        "Explore the waste classification data "
        "collected by EcoVision AI."
    )

    st.divider()

    if not history.empty:

        category_counts = history["Category"].value_counts()

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Category Distribution")

            st.bar_chart(category_counts)

        with col2:

            st.subheader("Prediction Confidence")

            st.line_chart(history["Confidence"])

        st.divider()

        st.subheader("Category Statistics")

        st.dataframe(
            category_counts.rename("Predictions"),
            use_container_width=True
        )

    else:

        st.info(
            "Analytics will appear after you make "
            "some predictions using AI Scanner."
        )


# ==========================================
# 11. HISTORY PAGE
# ==========================================

elif page == "History":

    st.markdown("# 🕘 Prediction History")

    st.write(
        "Review and download previous waste identification records."
    )

    st.divider()

    if not history.empty:

        search = st.text_input(
            "Search by waste category",
            placeholder="Example: plastic"
        )

        displayed_history = history.copy()

        if search:

            displayed_history = displayed_history[
                displayed_history["Category"]
                .astype(str)
                .str.contains(search, case=False, na=False)
            ]

        st.dataframe(
            displayed_history.iloc[::-1],
            use_container_width=True,
            hide_index=True
        )

        csv_data = displayed_history.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "⬇️ Download History",
            data=csv_data,
            file_name="ecovision_history.csv",
            mime="text/csv"
        )

        st.metric(
            "Total Recorded Predictions",
            total_predictions
        )

    else:

        st.info("No prediction history available yet.")


# ==========================================
# 12. ABOUT PAGE
# ==========================================

elif page == "About":

    st.markdown("# 🌍 About EcoVision AI")

    st.subheader(
        "Artificial Intelligence for a Cleaner Tomorrow"
    )

    st.write("""
    EcoVision AI is an AI-powered waste classification
    system developed for the AI Innovators Challenge 2026.

    It uses a trained MobileNetV2 computer vision model
    to identify waste images across six categories.
    """)

    st.divider()

    st.subheader("Technology Stack")

    technologies = [
        "Python",
        "PyTorch",
        "MobileNetV2",
        "Streamlit",
        "Pandas",
        "Pillow"
    ]

    tech_columns = st.columns(3)

    for index, technology in enumerate(technologies):

        with tech_columns[index % 3]:

            st.info(technology)

    st.divider()

    st.subheader("Our Mission")

    st.write("""
    Our mission is to make waste identification easier,
    encourage responsible segregation, and support
    environmental awareness through artificial intelligence.
    """)

    st.warning(
        "AI classification does not guarantee that an item "
        "is recyclable. Always follow local waste management rules."
    )

    st.caption(
        "EcoVision AI | AI Innovators Challenge 2026"
    )
