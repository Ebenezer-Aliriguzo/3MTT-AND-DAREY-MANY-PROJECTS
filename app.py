import streamlit as st
import joblib

# Load model and vectorizer
model = joblib.load("spam_classifier_model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

# Streamlit UI
st.set_page_config(page_title="SMS Spam Detector")
st.title("📩 Ebenezer's AI Detector for SMS Spam from Scammers (A.K.A. Yahoo Yahoo)")
st.write("Enter an SMS message to check if it's from a scammer or not.")

# Input box
user_input = st.text_area("Your message:")

if st.button("Detect"):
    if user_input:
        # Transform input
        transformed_input = vectorizer.transform([user_input])
        prediction = model.predict(transformed_input)[0]

        if prediction == "spam":
            st.error("🚫 Spam Detected from a Scammer, Run!")
        else:
            st.success("✅ Message is Not Spam.")
    else:
        st.warning("Please enter a message.")


# EXPLANATIONS OF THE PYTHON APP CODE

# import streamlit as st
# import joblib
# 🔹 Explanation:

# import streamlit as st: This brings in the Streamlit library, which allows us to create a web app for our ML model. We give it a short name st so we can use it easily later.

# import joblib: We use joblib to load saved machine learning models and other files (like vectorizers). It helps us reuse trained models without training them again.


# # Load model and vectorizer
# model = joblib.load("spam_classifier_model.pkl")
# vectorizer = joblib.load("vectorizer.pkl")
# 🔹 Explanation:

# joblib.load(...) reads the files we saved earlier.

# spam_classifier_model.pkl is our trained machine learning model — it knows how to detect spam.

# vectorizer.pkl is what helps us convert text messages into numbers (because models understand numbers, not raw text).


# # Streamlit UI
# st.set_page_config(page_title="SMS Spam Detector")
# 🔹 Explanation:

# This sets the title of the browser tab when someone visits your app.

# It makes the app look more professional.


# st.title("📩 Ebenezer's AI Detector for SMS Spam from Scammers (A.K.A. Yahoo Yahoo)")
# 🔹 Explanation:

# This is the main title shown on the Streamlit web page.

# It gives your app identity and fun branding.


# st.write("Enter an SMS message to check if it's from a scammer or not.")
# 🔹 Explanation:

# This displays a short instruction to the user on what they should do — type an SMS message.


# # Input box
# user_input = st.text_area("Your message:")
# 🔹 Explanation:

# This creates a text box where users can paste or type a message.

# The input is saved in the variable user_input.


# if st.button("Detect"):
# 🔹 Explanation:

# This creates a button labeled "Detect".

# The code inside this block only runs when the user clicks this button.


#     if user_input:
# 🔹 Explanation:

# This checks if the user actually typed something in the box.

# If yes, we go ahead and analyze it.


#         transformed_input = vectorizer.transform([user_input])
# 🔹 Explanation:

# We convert the user's message into the numerical format the model understands.

# We use the same vectorizer that we used during training.


#         prediction = model.predict(transformed_input)[0]
# 🔹 Explanation:

# The model makes a prediction on whether the message is spam or not.

# .predict(...) returns a list, so we take the first (and only) result using [0].


#         if prediction == "spam":
#             st.error("🚫 Spam Detected from a Scammer, Run!")
#         else:
#             st.success("✅ Message is Not Spam.")
# 🔹 Explanation:

# If the prediction is "spam", it shows a red warning message 🚫.

# If it's not spam, it shows a green success message ✅.

# These messages help users understand the result clearly.


#     else:
#         st.warning("Please enter a message.")
# 🔹 Explanation:

# If the user clicked the button without typing anything, this message reminds them to enter a message first.

# In Summary – The Flow:
# Import the tools you need (streamlit, joblib).

# Load your trained model and the vectorizer.

# Set up a simple and nice-looking UI using Streamlit.

# Allow the user to enter a message.

# When they click "Detect", the app:

# Converts the message into numbers,

# Predicts whether it is spam or not spam,

# And shows the result with a clear visual message.





# BELOW ARE NOT PART OF THE PRESENTATION
# import streamlit as st
# import joblib

# # Load model and vectorizer
# model = joblib.load("spam_classifier_model.pkl")
# vectorizer = joblib.load("vectorizer.pkl")

# # Streamlit UI
# st.set_page_config(page_title="SMS Spam Detector")
# st.title("📩 Ebenezer's AI for SMS Spam from Yahoo Boys")
# st.write("Enter an SMS message to check if it's spam or not.")

# # Input box
# user_input = st.text_area("Your message:")

# if st.button("Classify"):
#     if user_input:
#         # Transform input
#         transformed_input = vectorizer.transform([user_input])
#         prediction = model.predict(transformed_input)[0]

#         if prediction == "spam":
#             st.error("🚫 Spam Detected!")
#         else:
#             st.success("✅ Message is Not Spam.")
#     else:
#         st.warning("Please enter a message.")