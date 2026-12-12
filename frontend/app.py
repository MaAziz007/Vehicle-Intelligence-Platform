
import streamlit as st
import requests
import json

import os

API_URL = os.getenv(
    "API_URL",
    "https://vehicle-intelligence-api-9sj9.onrender.com/analyze"
)

st.set_page_config(
    page_title="Vehicle Intelligence Platform",
    page_icon="🚗",
    layout="wide"
)

st.title("🚗 Vehicle Intelligence Platform")
st.write("AI-powered vehicle detection and service analysis")

st.divider()

st.subheader("Submit Vehicle Details")

# Upload vehicle image
uploaded_image = st.file_uploader(
    "Upload CCTV / Vehicle Image",
    type=["jpg", "jpeg", "png"]
)

# Customer complaint
customer_message = st.text_area(
    "Customer Complaint",
    placeholder="Example: My car has a dent and scratches. I need urgent repair."
)

# Vehicle name
vehicle_name = st.text_input(
    "Vehicle Name",
    placeholder="Example: Swift Dzire"
)

if uploaded_image:
    st.image(
        uploaded_image,
        caption="Uploaded Vehicle Image",
        width=400
    )

# Analyze button
if st.button("Analyze Vehicle", type="primary"):

    if not uploaded_image or not customer_message.strip() or not vehicle_name.strip():
        st.warning("Please upload an image and enter all vehicle details.")

    else:
        with st.spinner("Analyzing vehicle information..."):

            try:
                uploaded_image.seek(0)

                files = {
                    "image": (
                        uploaded_image.name,
                        uploaded_image.getvalue(),
                        uploaded_image.type
                    )
                }

                data = {
                    "customer_message": customer_message,
                    "vehicle_name": vehicle_name
                }

                response = requests.post(
                    API_URL,
                    files=files,
                    data=data,
                    timeout=180
                )

                if response.status_code == 200:
                    result = response.json()
                    record = result["service_record"]

                    st.success("Vehicle analysis completed successfully!")

                    st.subheader("Vehicle Detection")
                    st.json(record["vehicle_detection"])

                    st.subheader("Customer Details")
                    st.json(record["customer_details"])

                    st.subheader("Vehicle Metadata")
                    st.json(record["vehicle_metadata"])

                    st.subheader("Service Priority")
                    priority = record["service_priority"]
                    st.metric("Priority", priority.upper())

                    st.download_button(
                        "Download Service Record (JSON)",
                        data=json.dumps(result, indent=4),
                        file_name="vehicle_service_record.json",
                        mime="application/json"
                    )

                else:
                    st.error(f"API Error: {response.text}")

            except requests.exceptions.ConnectionError:
                st.error("Cannot connect to the API. Please start FastAPI first.")

            except requests.exceptions.RequestException as error:
                st.error(f"Request failed: {error}")

            except Exception as error:
                st.error(f"Unexpected error: {error}")
