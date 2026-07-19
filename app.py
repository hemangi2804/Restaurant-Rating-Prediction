import streamlit as st
import pandas as pd
import pickle
import base64

# -----------------------------
# Load Model and Encoders
# -----------------------------

with open("restaurant_rating_model.pkl", "rb") as file:
    model = pickle.load(file)

with open("encoders.pkl", "rb") as file:
    encoders = pickle.load(file)

with open("feature_names.pkl", "rb") as file:
    feature_names = pickle.load(file)
with open("style.css") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )
# -----------------------------
# Page Configuration
# -----------------------------

st.set_page_config(
    page_title="Restaurant Rating Predictor",
    page_icon="🍽",
    layout="wide"
)

def get_base64(image_file):
    with open(image_file, "rb") as img:
        return base64.b64encode(img.read()).decode()

img = get_base64("background.png")

st.markdown(
    f"""
    <style>
    .stApp {{
        background-image: url("data:image/jpg;base64,{img}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    </style>
    """,
    unsafe_allow_html=True
)
# -----------------------------
# Sidebar
# -----------------------------

st.sidebar.title("🍽 Restaurant Rating Predictor")

st.sidebar.markdown("## About Project")

st.sidebar.write("""
This application predicts restaurant ratings using a Machine Learning model.

### Algorithm Used
- Random Forest Regressor

### Technologies
- Python
- Streamlit
- Scikit-learn
- Pandas
- NumPy
""")

st.sidebar.info("Built as an End-to-End Machine Learning Project.")

# -----------------------------
# Title
# -----------------------------

st.title("🍽 Restaurant Rating Prediction System")

st.write(
    "Enter the restaurant details below and click **Predict Rating** to estimate the restaurant rating."
)

st.divider()

# -----------------------------
# Input Section
# -----------------------------

st.header("📋 Restaurant Details")

col1, col2 = st.columns(2)

with col1:

    average_cost = st.number_input(
        "Average Cost for Two (₹)",
        min_value=0,
        value=500,
        step=50
    )

    votes = st.number_input(
        "Number of Votes",
        min_value=0,
        value=100,
        step=10
    )

    price_range = st.selectbox(
        "Price Range",
        [1, 2, 3, 4]
    )

with col2:

    online_delivery = st.selectbox(
        "Online Delivery",
        sorted(encoders["Has Online delivery"].classes_)
    )

    table_booking = st.selectbox(
        "Table Booking",
        sorted(encoders["Has Table booking"].classes_)
    )

    city = st.selectbox(
    "City",
    list(encoders["City"].classes_)
)

cuisine = st.selectbox(
    "Cuisine",
    list(encoders["Cuisines"].classes_)
)

st.divider()

predict = st.button(
    "🔍 Predict Rating",
    use_container_width=True
)

# -----------------------------
# Prediction
# -----------------------------

if predict:

    if average_cost <= 0:

        st.warning("Please enter a valid Average Cost.")

    else:

        try:

            city_encoded = encoders["City"].transform([city])[0]

            cuisine_encoded = encoders["Cuisines"].transform([cuisine])[0]

            table_booking_encoded = encoders["Has Table booking"].transform([table_booking])[0]

            online_delivery_encoded = encoders["Has Online delivery"].transform([online_delivery])[0]

            input_data = pd.DataFrame(
                [[
                    average_cost,
                    votes,
                    price_range,
                    city_encoded,
                    cuisine_encoded,
                    table_booking_encoded,
                    online_delivery_encoded
                ]],
                columns=feature_names
            )

            prediction = model.predict(input_data)[0]

            prediction = round(float(prediction), 2)

            st.success("Prediction Completed Successfully!")

            st.subheader("⭐ Prediction Result")

            st.metric(
                label="Predicted Restaurant Rating",
                value=f"{prediction} / 5 ⭐"
            )

            st.progress(min(prediction / 5, 1.0))

            if prediction >= 4.5:

                st.success("🌟 Excellent Restaurant")

            elif prediction >= 4:

                st.info("😊 Very Good Restaurant")

            elif prediction >= 3:

                st.warning("🙂 Average Restaurant")

            else:

                st.error("😕 Needs Improvement")

            with st.expander("📄 View Entered Details"):

                st.write(f"Average Cost for Two : ₹{average_cost}")
                st.write(f"Votes : {votes}")
                st.write(f"Price Range : {price_range}")
                st.write(f"City : {city}")
                st.write(f"Cuisine : {cuisine}")
                st.write(f"Table Booking : {table_booking}")
                st.write(f"Online Delivery : {online_delivery}")

        except Exception as e:

            st.error(f"Prediction Error : {e}")

st.divider()

# -----------------------------
# Model Information
# -----------------------------

st.subheader("🤖 Model Information")

col1, col2 = st.columns(2)

with col1:

    st.write("**Algorithm Used:** Random Forest Regressor")
    st.write("**Problem Type:** Regression")
    st.write("**Target Variable:** Aggregate Rating")
    st.write("**Input Features:** 7")

with col2:

    st.write("**Evaluation Metrics:**")
    st.write("- MAE")
    st.write("- MSE")
    st.write("- RMSE")
    st.write("- R² Score")

st.divider()

# -----------------------------
# About Project
# -----------------------------

st.subheader("📖 About this Project")

st.write("""
This project predicts restaurant ratings using Machine Learning.

### Project Workflow

- Data Collection
- Data Cleaning
- Exploratory Data Analysis (EDA)
- Feature Selection
- Label Encoding
- Model Training
- Model Evaluation
- Cross Validation
- Hyperparameter Tuning
- Model Serialization using Pickle
- Deployment using Streamlit
""")

st.divider()

# -----------------------------
# Business Benefits
# -----------------------------

st.subheader("💼 Business Benefits")

st.markdown("""
- Helps restaurant owners understand factors affecting customer ratings.
- Supports pricing strategy decisions.
- Assists food delivery platforms in recommending restaurants.
- Enables data-driven business decisions.
- Improves customer satisfaction through predictive analytics.
""")

st.divider()

# -----------------------------
# Footer
# -----------------------------

st.caption(
    "Developed by Hemangi Mistari | Restaurant Rating Prediction using Machine Learning | Streamlit"
)