# Career Digital Twin 🤖💼

An interactive AI Agent built with **Gradio** that acts as a personal career digital twin—representing **Manikantan**, answering questions about his background, skills, and projects, and engaging with potential employers and recruiters.

> **Live Demo:** [Career-Digital-Twin](https://career-digital-twin-eg4p.onrender.com/)

---

## ✨ Features

- **Interactive Conversational UI:** Custom-styled Gradio chat interface (`app.py`, `styles.py`) with quick-start example prompts for recruiters and hiring managers.
- **Grounded Career Context:** Uses structured professional background data (`summary.txt`, `Manikantan-LinkedIn.pdf.pdf`) loaded via `context.py` so responses stay accurate to real experience and projects.
- **Agentic Tool Calling:** Equipped with custom tools (`tools.py`) to handle actions such as logging recruiter inquiries, capturing contact details, or triggering notifications.
- **Notebook Prototyping:** Includes `twin.ipynb` for experimenting with prompts, context retrieval, and agent behavior before deploying to production.

---

## 🗂️ Project Structure

```text
Career-Digital-Twin/
├── app.py                        # Main Gradio application and chat interface
├── context.py                    # Loads and formats LinkedIn profile & summary context
├── tools.py                      # Custom agent tools (e.g., lead capture / notifications)
├── styles.py                     # Custom CSS, JS, and profile header UI components
├── summary.txt                   # Curated professional summary and career highlights
├── Manikantan-LinkedIn.pdf.pdf   # LinkedIn profile export used as knowledge base
├── twin.ipynb                    # Jupyter notebook for development and testing
├── requirements.txt              # Python dependencies (Gradio 6.14.0, LLM SDKs, etc.)
└── README.md                     # Project documentation
```

---

## 🚀 Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com](https://github.com/ManiSaliyan/Career-Digital-Twin.git
cd Career-Digital-Twin
```

### 2. Install Dependencies
Using **uv** (recommended):
```bash
uv sync
```
Or using **pip**:
```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables
Create a `.env` file in the root directory and add your API credentials:
```env
OPENAI_API_KEY=your_api_key_here
# Add any additional keys used in tools.py (e.g., Pushover, Resend, or OpenRouter keys)
```

### 4. Run Locally
Using **uv**:
```bash
uv run app.py
```
Or using **Python**:
```bash
python app.py
```
Open your browser and navigate to `http://127.0.0.1:7860`.

---

## ☁️ Deployment (Render)

To deploy this Gradio app as a Web Service on **Render**:
1. Connect this GitHub repository to a new **Web Service** on Render.
2. Set the **Build Command**:
   ```bash
   pip install -r requirements.txt
   ```
3. Set the **Start Command**:
   ```bash
   python app.py
   ```
4. Add your `.env` keys under **Environment → Environment Variables**.

---

## 🛠️ Tech Stack

- **Frontend / UI:** Gradio (`6.14.0`), Custom CSS & HTML
- **Backend / Agent Logic:** Python, OpenAI / LLM APIs, Function Calling
- **Document Parsing:** PDF & Text Context Extraction

---

## 📬 Connect

- **GitHub:** [@ManiSaliyan](https://github.com/ManiSaliyan)
- **LinkedIn:** `[@manikantan2006](https://www.linkedin.com/in/manikantan2006/)`
