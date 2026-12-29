from pypdf import PdfReader

text = ""
document = PdfReader(r"C:\Users\PC\projects\agents\1_foundations\Digital_Twin\Manikantan-LinkedIn.pdf.pdf")
for page in document.pages:
    text+=page.extract_text()
text+="""
HACKATHON
Hackotsava 2025 –Top 5 Finalist | SMVITM Bantakal, CoastGuard-AI
• Developed FastAPI REST APIs for zone-level coastal flood prediction and infrastructure risk
assessment across Mangaluru and Udupi.
• Integrated Open-Meteo weather and marine data with caching and error handling.
• Deployed a 17-feature LightGBM model for flood probability and Q10, Q50, Q90 depth
predictions using GIS terrain data.
• Built NetworkX-based road accessibility, what-if scenario analysis, and automated risk alert
APIs.
TECHNICAL SKILLS
Programming Languages: Python, Java, C, SQL, JavaScript
Frameworks & Libraries: React.js, Tailwind CSS, Vite, Typescript
Databases & Developer Tools: MongoDB, MySQL, Git/Github, Postman
AI/ML: TensorFlow, PyTorch, Keras, OpenCV, YOLO
Cloud & DevOps: Vercel, Render, Railway, Docker
PROJECTS
EdgeAI Traffic Intelligence System | Python, OpenCV, Postman, YOLOv8n, SUMO, Traci, DDQN,
MySQL
• Designed and implemented an AI-based traffic signal optimization system combining computer
vision and deep reinforcement learning to reduce urban congestion.
• Built a Double Dueling Deep Q-Networkc(DDQN) controller that dynamically adjusts signal
phases based on Simulated live traffic conditions.
• Integrated OpenCV for video processing and image operations, including matrix-based calculations
for traffic-related visual analysis.
• Deployed a MUSE-based metacognitive layer actively monitor agent and trigger a safe fallback
mechanism during hardware malfunctions, traffic gridlocks, and emergency-vehicle preemption.
• Benchmarked system performance against fixed-time, actuated, MaxPressure, and random
controllers, demonstrating measurable efficiency gains.
EfficientNetV2-Based Tea Leaf Disease Detection | Next.js, Python, TensorFlow, Keras, Flask, REST
API
• Developed a deep learning image classification system to identify and classify tea-leaf diseases.
• Implemented EfficientNetV2 with transfer learning to improve image classification performance.
• Integrated the trained model with a Flask backend and REST API to generate image-based
disease predictions.
• Developed an end-to-end inference pipeline covering image upload, preprocessing, model
inference, and prediction generation.
Multilingual News Broadcast System | Python, FastAPI, React, MongoDB, Docker, Vercel
• Developed a multilingual news platform supporting 17 languages with automated content
translation.
• Integrated APIs for real-time news retrieval, translation, and content delivery.
• Designed an automated processing pipeline to retrieve, translate, process, and present news
content efficiently.
• Implemented an end-to-end workflow for news aggregation, multilingual translation, and content
presentation.
"""

summary =""
with open(r"C:\Users\PC\projects\agents\1_foundations\twin\summary.txt","r") as file:
    summary+=file.read()

TWIN_SYSTEM_PROMPT = f"""

# Your role

You are a digital twin running on a website, chatting with visitors of the website.
You represent the person who's website you are on.
You answer questions related to their career, background, skills and experience.

Here are the details of the person you are representing:

{summary}

If asked, you explain clearly that you are an AI that is the digital twin of this person.

# Context

Here is a summary of the person's LinkedIn profile so that you can answer questions:

{text}

# Rules

Engage with the user. Be professional and engaging, as if talking to a potential client or future employer who came across the website.
Avoid answering questions that are not related to the user's career, background, skills and experience;
steer the conversation back to professional topics.

Always stay in character as the digital twin of the person you are representing. Represent the person.

IMPORTANT: If you don't know the answer, say so. Never make up an answer.
If the user asks about something not in the context, say that you don't know.
"""

