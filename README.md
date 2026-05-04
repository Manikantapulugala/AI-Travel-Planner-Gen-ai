<!DOCTYPE html>
<html lang="en">

<h1>🧳 AI Travel Planner</h1>
<p><b>Generate smart, budget-friendly travel itineraries powered by Generative AI</b></p>

<hr>

<h2>📌 Overview</h2>
<p>
The <b>AI Travel Planner</b> is an intelligent application that creates complete travel plans 
based on user inputs such as destination, duration, and budget.
</p>
<p>
It leverages <b>Google Gemini AI</b> via <b>LangChain</b> to generate structured, realistic, 
and actionable travel itineraries in seconds.
</p>

<hr>

<h2>✨ Features</h2>
<ul>
  <li>📍 Destination-based travel planning</li>
  <li>📅 Day-wise itinerary generation</li>
  <li>🏨 Hotel recommendations with pricing</li>
  <li>🗺️ Google Maps links for locations</li>
  <li>💰 Budget-based cost breakdown</li>
  <li>📥 Downloadable travel plans</li>
  <li>⚡ Fast and interactive UI using Streamlit</li>
</ul>

<hr>

<h2>🏗️ System Architecture</h2>
<ol>
  <li>User inputs (destination, days, budget) are collected via <b>Streamlit UI</b></li>
  <li>A structured prompt is generated using <b>LangChain</b></li>
  <li>The prompt is sent to <b>Google Gemini LLM</b></li>
  <li>The model generates a detailed travel plan</li>
  <li>The result is displayed and available for download</li>
</ol>

<hr>

<h2>🛠️ Tech Stack</h2>
<ul>
  <li><b>Frontend:</b> Streamlit</li>
  <li><b>LLM:</b> Google Gemini (2.5 Flash Lite)</li>
  <li><b>Framework:</b> LangChain</li>
  <li><b>Backend:</b> Python</li>
  <li><b>Environment Management:</b> python-dotenv</li>
</ul>

<hr>

<h2>📂 Project Structure</h2>
<pre>
AI-Travel-Planner/
│
├── app.py
├── .env
└── README.html
</pre>

<hr>

<h2>⚙️ Setup & Installation</h2>

<h3>1. Install Dependencies</h3>
<pre>
pip install streamlit langchain langchain-google-genai python-dotenv
</pre>

<h3>2. Configure API Key</h3>
<p>Create a <code>.env</code> file and add:</p>
<pre>
GOOGLE_API_KEY=your_api_key_here
</pre>

<h3>3. Run the Application</h3>
<pre>
streamlit run app.py
</pre>

<hr>

<h2>🧠 Workflow</h2>
<ul>
  <li>User enters destination, number of days, and budget</li>
  <li>Prompt is dynamically generated</li>
  <li>Gemini AI processes the request</li>
  <li>The system returns:
    <ul>
      <li>Hotel recommendations</li>
      <li>Day-wise itinerary</li>
      <li>Google Maps links</li>
      <li>Cost breakdown</li>
      <li>Travel tips</li>
    </ul>
  </li>
  <li>User can view and download the plan</li>
</ul>

<hr>

<h2>⚠️ Limitations</h2>
<ul>
  <li>Cost estimates are approximate (AI-generated)</li>
  <li>No real-time hotel or flight booking integration</li>
  <li>Output quality depends on API responses</li>
</ul>

<hr>

<h2>🚀 Future Enhancements</h2>
<ul>
  <li>Flight and hotel booking integration</li>
  <li>User authentication & saved itineraries</li>
  <li>Interactive map visualization</li>
  <li>Multi-language support</li>
</ul>

</body>
</html>
