import pandas as pd
from datetime import datetime
from pathlib import Path
# Prediction history configuration
PROJECT_DIR = Path(__file__).resolve().parent.parent
HISTORY_DIR = PROJECT_DIR / "history"
HISTORY_FILE = HISTORY_DIR / "prediction_history.csv"

HISTORY_DIR.mkdir(exist_ok=True)

def save_prediction(category, confidence):
    new_record = pd.DataFrame([{
        "Date and Time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Category": category,
        "Confidence": round(confidence, 2)
    }])

    if HISTORY_FILE.exists():
        new_record.to_csv(
            HISTORY_FILE,
            mode="a",
            header=False,
            index=False
        )
    else:
        new_record.to_csv(HISTORY_FILE, index=False)
import streamlit as st
from PIL import Image

from predict import predict_image


st.set_page_config(
    page_title="EcoVision AI",
    page_icon="♻️",
    layout="centered"
)

st.title("♻️ EcoVision AI")
st.subheader("AI-Powered Waste Identification System")

st.write(
    "Upload an image and let our AI model "
    "identify its waste category."
)

st.divider()
st.header("📸 Upload Waste Image")

uploaded_file = st.file_uploader(
    "Choose an image",
    type=["jpg", "jpeg", "png"]
)

recommendations = {
    "cardboard": [
        "Keep cardboard clean and dry.",
        "Flatten boxes to save space.",
        "Remove tape where practical.",
        "Use an accepted cardboard recycling collection."
    ],
    "glass": [
        "Keep glass separate from other waste.",
        "Avoid handling broken glass directly.",
        "Check local glass recycling rules.",
        "Use a designated glass collection point."
    ],
    "metal": [
        "Separate metal from other materials.",
        "Keep it free from unnecessary contamination.",
        "Avoid handling sharp or hazardous scrap.",
        "Use an appropriate metal recycling collection."
    ],
    "paper": [
        "Keep paper clean and dry.",
        "Separate it from food waste.",
        "Remove plastic covers where practical.",
        "Use an accepted paper recycling collection."
    ],
    "plastic": [
        "Check the plastic type and local recycling rules.",
        "Empty and rinse containers where appropriate.",
        "Separate different materials when possible.",
        "Use an accepted plastic recycling collection."
    ],
    "trash": [
        "Separate general waste from recyclable materials.",
        "Check whether components can be recycled separately.",
        "Keep hazardous items out of ordinary household waste.",
        "Follow local municipal waste collection guidance."
    ]
}

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(
        image,
        caption="Uploaded waste image",
        use_container_width=True
    )

    if st.button("Identify Waste", type="primary"):

        with st.spinner("AI is analysing your image..."):

            try:
                result = predict_image(image)

                category = result["category"].lower()
                confidence = result["confidence"]

                save_prediction(category, confidence)

                st.divider()
                st.header("🔍 AI Prediction")

                st.success(
                    f"Predicted category: {category.upper()}"
                )

                st.metric(
                    "Model confidence",
                    f"{confidence:.2f}%"
                )

                if confidence < 60:
                    st.warning(
                        "The model is uncertain. "
                        "Please verify this prediction."
                    )

                st.subheader("Category probabilities")

                for name, probability in result["probabilities"].items():
                    st.write(
                        f"{name.capitalize()}: {probability:.2f}%"
                    )
                    st.progress(
                        min(1.0, probability / 100)
                    )

                st.divider()
                st.header("♻️ Waste Disposal Recommendation")

                st.subheader(
                    f"Recommended guidance for {category.capitalize()}"
                )

                for step in recommendations.get(category, []):
                    st.write("• " + step)

                st.info(
                    "Actual recycling options depend on "
                    "your local waste collection facilities."
                )

            except Exception as error:
                st.error(f"Prediction failed: {error}")

else:
    st.info("Upload an image to begin.")
# Prediction History
st.divider()
st.header("📊 Prediction History")

if HISTORY_FILE.exists():

    history = pd.read_csv(HISTORY_FILE)

    if not history.empty:

        st.dataframe(
            history.iloc[::-1],
            use_container_width=True
        )

        st.metric(
            "Total predictions",
            len(history)
        )

        csv_data = history.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            label="⬇️ Download Prediction History",
            data=csv_data,
            file_name="ecovision_prediction_history.csv",
            mime="text/csv"
        )

    else:
        st.info("No predictions recorded yet.")

else:
    st.info("No predictions recorded yet.")
st.divider()

st.caption(
    "EcoVision AI | AI Innovators Challenge 2026"
)

st.caption("Building a cleaner future 🌍")
