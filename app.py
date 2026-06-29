import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

# Load API key
load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")

# LLM
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0.7
)

st.title("🧳 AI Travel Planner (Hotels + Maps)")

# Inputs
destination = st.text_input("Enter Destination")
days = st.number_input("Number of Days", min_value=1, max_value=15)
budget = st.text_input("Budget (e.g. 20000 INR)")

if st.button("🚀 Generate Plan"):

    if not destination or not budget:
        st.warning("Please fill all fields")
    else:
        with st.spinner("Planning your trip..."):

            prompt = ChatPromptTemplate.from_template("""
You are a smart travel planner.

Create a detailed travel plan.

Destination: {destination}
Days: {days}
Budget: {budget}

INCLUDE:

1. 🏨 HOTEL SUGGESTIONS (3):
- Name
- Area
- Price per night (INR)
- Short reason

2. 📅 DAY-WISE ITINERARY:
- Day 1, Day 2...
- Places + activities

3. 📍 GOOGLE MAP LINKS:
For each place give link like:
https://www.google.com/maps/search/<place name>

4. 💰 COST BREAKDOWN:
- Hotel total
- Food estimate
- Travel estimate

5. ✨ TRAVEL TIPS

Keep it realistic and budget-friendly.
""")

            chain = prompt | llm

            result = chain.invoke({
                "destination": destination,
                "days": days,
                "budget": budget
            })

            plan = result.content

            st.success("✅ Travel Plan Ready!")

            # Show output
            st.text_area("Your Travel Plan", plan, height=500)

            # Download
            st.download_button(
                label="📥 Download Plan",
                data=plan,
                file_name="travel_plan.txt",
                mime="text/plain"
            )
