
import streamlit as st
import joblib

model = joblib.load("spam_detection_model.pkl")

st.title("SMS Spam Detection App")

st.write("Enter your SMS message below:")

message = st.text_area("Your Message")

if st.button("Predict"):

    if message.strip() == "":
        st.warning("Please enter a message")

    else:
        prediction = model.predict([message])[0]

        if prediction == "spam":
            st.error("This is a SPAM message!")
        else:
            st.success("This is a HAM message!")
