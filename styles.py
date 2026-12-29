"""Styling constants and Gradio layout helpers for the digital twin app."""

import gradio as gr

GOLD = "#ecad0a"
BLUE = "#209dd7"
PURPLE = "#753991"

PROFILE = {
    "name": "Manikantan",
    "headline": "Agentic AI . Orchestrators & Multi-Agent Systems |LangChain - LangGraph RAG-MCP |Java | Python",
    "avatar_url": "https://i.ibb.co/qVy9jG8/profile-image.jpg",  # Replace with your photo path/URL
}

EXAMPLES = [
    "Tell me about your background and experience.",
    "What kinds of projects are you working on now?",
    "What are your strongest technical skills?",
    "How can I get in touch with you?",
]

CSS = """
:root {
  --twin-gold: #0a66c2;          /* Primary accent: LinkedIn Blue */
  --twin-blue: #0a66c2;          /* User message bubble */
  --twin-purple: #004182;        /* Darker navy accent stripe */
  --twin-bg: #0f172a;            /* Dark mode: deep slate */
  --twin-surface: #1e293b;
  --twin-surface-2: #334155;
  --twin-border: #334155;
  --twin-border-strong: #475569;
  --twin-text: #f8fafc;
  --twin-muted: #94a3b8;
}

body:not(.dark) {
  --twin-bg: #f3f2ef;            /* LinkedIn's warm off-white page bg */
  --twin-surface: #ffffff;
  --twin-surface-2: #eef3f8;     /* Soft ice-blue assistant bubble */
  --twin-border: #e0dfdc;
  --twin-border-strong: #b9b9b9;
  --twin-text: #191919;
  --twin-muted: #666666;
}

footer, .built-with, .show-api, .api-docs { display: none !important; }

html, body, gradio-app { background: var(--twin-bg) !important; }

/* ---------- Stable layout ---------- */
.gradio-container {
  background: var(--twin-bg) !important;
  color: var(--twin-text) !important;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
  width: 100% !important;
  max-width: 880px !important;
  min-width: 0 !important;
  margin: 0 auto !important;
  padding: 32px 24px 48px !important;
}
.gradio-container .main, .gradio-container .contain, .gradio-container .wrap {
  width: 100% !important;
  max-width: 100% !important;
  min-width: 0 !important;
}
.gradio-container * { min-width: 0; }

/* ---------- LinkedIn-style centered profile header ---------- */
.twin-profile-header {
  display: flex;
  flex-direction: column;
  align-items: center;
  text-align: center;
  padding: 12px 16px 20px;
  margin-bottom: 14px;
  border-bottom: 1px solid var(--twin-border);
}

.twin-avatar-wrap {
  width: 104px;
  height: 104px;
  border-radius: 9999px !important;
  padding: 3px;
  background: linear-gradient(135deg, var(--twin-gold), var(--twin-blue), var(--twin-purple));
  margin-bottom: 12px;
  flex-shrink: 0;
}

.twin-avatar {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: 9999px !important;
  border: 3px solid var(--twin-bg);
  display: block;
}

.twin-name {
  margin: 0;
  font-size: 24px;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: var(--twin-text);
}

.twin-bio {
  margin: 6px 0 0;
  max-width: 540px;
  font-size: 14px;
  line-height: 1.5;
  color: var(--twin-muted);
}

/* ---------- Title (if still used anywhere) ---------- */
.gradio-container h1 {
  color: var(--twin-text) !important;
  font-size: 26px !important;
  font-weight: 700 !important;
  letter-spacing: -0.02em !important;
  border-left: 3px solid var(--twin-gold);
  padding-left: 12px !important;
  margin: 4px 0 8px !important;
  text-align: left !important;
}

/* ---------- Sharp corners on structural pieces ---------- */
.chatbot, .chatbot *, .form,
button:not(.twin-starter-btn), input, textarea,
.examples button {
  border-radius: 0 !important;
}

/* ---------- Block surfaces ---------- */
.block, .form { background: transparent !important; box-shadow: none !important; }

/* ---------- Hide the Chatbot label / header strip ---------- */
.chatbot > .block-label,
.chatbot > label,
.chatbot .label-wrap,
.chatbot .block-label,
.chatbot > .label-container {
  display: none !important;
}

/* ---------- Chatbot frame ---------- */
.chatbot, .chatbot.block {
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border) !important;
  min-height: 420px !important;
  box-shadow: none !important;
}
.chatbot .placeholder, .chatbot .placeholder * { color: var(--twin-muted) !important; }

/* ---------- Starter example chips (removed after first message) ---------- */
.twin-starter-wrap {
  margin-top: 12px;
}
.twin-starter-label {
  font-family: 'JetBrains Mono', 'SF Mono', Menlo, monospace;
  font-size: 11px;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--twin-muted);
  margin-bottom: 8px;
  text-align: center;
}
.twin-starter-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 8px;
}
button.twin-starter-btn {
  border-radius: 9999px !important;
  text-transform: none !important;
  letter-spacing: 0 !important;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
  font-size: 13px !important;
  font-weight: 400 !important;
  min-height: 40px !important;
  padding: 8px 14px !important;
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border) !important;
  color: var(--twin-text) !important;
  justify-content: flex-start !important;
  text-align: left !important;
}
button.twin-starter-btn:hover {
  border-color: var(--twin-blue) !important;
  color: var(--twin-blue) !important;
}

/* CSS fallback if chat already has messages */
.twin-chat-started .twin-starter-wrap {
  display: none !important;
}

/* ---------- Message rows: strip parent backgrounds ---------- */
.message-row,
.message-row > div,
.message-row .role,
.message-wrap, .bubble-wrap {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

/* ---------- Reset borders on every bubble variant first ---------- */
.message-row .message,
.message-row .message-bubble,
.message-row .bubble {
  border: 0 !important;
  box-shadow: none !important;
  padding: 6px 10px !important;
}

/* ---------- Bubble backgrounds (broad to cover Gradio variants) ---------- */
.message-row.user-row .message,
.message-row.user-row .message-bubble,
.message-row.user-row .bubble,
.message-row[data-role="user"] .message,
.message-row[data-role="user"] .message-bubble {
  background: var(--twin-blue) !important;
  color: #ffffff !important;
}

.message-row.bot-row .message,
.message-row.bot-row .message-bubble,
.message-row.bot-row .bubble,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .message-bubble {
  background: var(--twin-surface-2) !important;
  color: var(--twin-text) !important;
}

/* ---------- Purple stripe ---------- */
.message-row.bot-row .message,
.message-row.bot-row .bubble,
.message-row.bot-row .message-bubble,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .bubble,
.message-row[data-role="assistant"] .message-bubble {
  border-left: 2px solid var(--twin-purple) !important;
}

.message-row.bot-row .message .message,
.message-row.bot-row .message .bubble,
.message-row.bot-row .message .message-bubble,
.message-row.bot-row .bubble .message,
.message-row.bot-row .bubble .bubble,
.message-row.bot-row .bubble .message-bubble,
.message-row.bot-row .message-bubble .message,
.message-row.bot-row .message-bubble .bubble,
.message-row.bot-row .message-bubble .message-bubble,
.message-row[data-role="assistant"] .message .message,
.message-row[data-role="assistant"] .message .bubble,
.message-row[data-role="assistant"] .message .message-bubble,
.message-row[data-role="assistant"] .bubble .message,
.message-row[data-role="assistant"] .bubble .bubble,
.message-row[data-role="assistant"] .bubble .message-bubble,
.message-row[data-role="assistant"] .message-bubble .message,
.message-row[data-role="assistant"] .message-bubble .bubble,
.message-row[data-role="assistant"] .message-bubble .message-bubble {
  border-left: 0 !important;
}

/* ---------- Uniform font size in bubbles ---------- */
.message-row .message,
.message-row .message-bubble,
.message-row .bubble {
  font-size: 14px !important;
  line-height: 1.55 !important;
}
.message-row .message p,
.message-row .message-bubble p,
.message-row .bubble p,
.message-row .prose p {
  font-size: 14px !important;
  line-height: 1.55 !important;
  margin: 0 0 8px !important;
  color: inherit !important;
}
.message-row .message p:last-child,
.message-row .message-bubble p:last-child,
.message-row .bubble p:last-child,
.message-row .prose p:last-child { margin-bottom: 0 !important; }

/* Strip stray internal borders/backgrounds from anything inside a bubble */
.message-row .message *,
.message-row .message-bubble *,
.message-row .bubble * {
  background: transparent !important;
  border-color: transparent !important;
  box-shadow: none !important;
  color: inherit !important;
}
.message-row .message a,
.message-row .message-bubble a {
  color: var(--twin-gold) !important;
  text-decoration: underline;
}

/* ---------- Input row alignment ---------- */
.input-row,
.gr-input-row,
.chat-input-row,
form[class*="input"] { align-items: stretch !important; }

textarea, input[type="text"] {
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border) !important;
  color: var(--twin-text) !important;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
  font-size: 14px !important;
  padding: 12px 14px !important;
  line-height: 1.4 !important;
  min-height: 48px !important;
}
textarea:focus, input[type="text"]:focus {
  border-color: var(--twin-gold) !important;
  outline: none !important;
  box-shadow: 0 0 0 1px var(--twin-gold) !important;
}
textarea::placeholder, input::placeholder { color: var(--twin-muted) !important; }

/* ---------- Buttons ---------- */
button:not(.twin-starter-btn) {
  font-family: 'JetBrains Mono', 'SF Mono', Menlo, monospace !important;
  letter-spacing: 0.12em !important;
  text-transform: uppercase !important;
  font-size: 11px !important;
  font-weight: 600 !important;
  border: 1px solid var(--twin-border) !important;
  background: transparent !important;
  color: var(--twin-text) !important;
  padding: 0 16px !important;
  min-height: 48px !important;
  align-self: stretch !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  cursor: pointer;
  transition: background 0.12s ease, color 0.12s ease, border-color 0.12s ease;
}
button:not(.twin-starter-btn):hover {
  border-color: var(--twin-gold) !important;
  color: var(--twin-gold) !important;
}

button.primary,
button[variant="primary"],
button.submit,
button.submit-button,
.submit-button,
button.lg.primary {
  background: var(--twin-gold) !important;
  border: 1px solid var(--twin-gold) !important;
  color: #111111 !important;
  min-height: 48px !important;
  align-self: stretch !important;
  padding: 0 14px !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
}
button.primary:hover,
button.submit:hover,
.submit-button:hover,
button.lg.primary:hover {
  background: #ffc320 !important;
  border-color: #ffc320 !important;
  color: #111111 !important;
}

/* ---------- Submit-button icon ---------- */
button.submit svg,
button.submit-button svg,
.submit-button svg,
button.primary svg,
button[variant="primary"] svg {
  width: 18px !important;
  height: 18px !important;
  margin: 0 auto !important;
  display: block !important;
  align-self: center !important;
  color: #111111 !important;
  fill: currentColor !important;
  stroke: currentColor !important;
}

/* ---------- Icon buttons (clear, retry, copy) ---------- */
.icon-button, .chatbot .icon-button {
  color: var(--twin-muted) !important;
  background: transparent !important;
  border: 0 !important;
  min-height: 0 !important;
  align-self: auto !important;
  padding: 4px !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
}
.icon-button:hover, .chatbot .icon-button:hover { color: var(--twin-gold) !important; }

/* ---------- Scrollbar ---------- */
::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: var(--twin-bg); }
::-webkit-scrollbar-thumb { background: var(--twin-border-strong); }
::-webkit-scrollbar-thumb:hover { background: var(--twin-purple); }

/* ---------- Selection ---------- */
::selection { background: var(--twin-gold); color: #111111; }

/* ---------- Mobile ---------- */
@media (max-width: 640px) {
  .gradio-container { padding: 22px 14px 36px !important; }
  .twin-starter-grid { grid-template-columns: 1fr; }
  .gradio-container h1 { font-size: 22px !important; }
}

/* Keep Chatbot action bars (share, delete, copy) anchored instead of stretching/jumping */
.chatbot [class*="toolbar"],
.chatbot [class*="action"],
.chatbot [class*="button-panel"],
.chatbot .icon-button,
.chatbot .icon-button-wrapper,
.chatbot button[aria-label*="Copy"],
.chatbot button[aria-label*="Share"],
.chatbot button[aria-label*="Delete"],
.chatbot button[aria-label*="Retry"] {
  min-height: 0 !important;
  height: auto !important;
  width: auto !important;
  padding: 4px !important;
  margin: 0 !important;
  align-self: center !important;
  flex: 0 0 auto !important;
  letter-spacing: 0 !important;
  text-transform: none !important;
}
"""

JS = """
() => {
  document.title = 'Digital Twin';

  const focusInput = () => {
    const areas = document.querySelectorAll('textarea');
    if (areas.length) areas[areas.length - 1].focus();
  };
  setTimeout(focusInput, 300);

  const syncStarterState = () => {
    const container = document.querySelector('.gradio-container');
    const chatbot = document.querySelector('.chatbot');
    if (!container || !chatbot) return;
    const hasMessages = Boolean(
      chatbot.querySelector('.message-row, [data-testid="bot"], [data-testid="user"], .user-row, .bot-row')
    );
    container.classList.toggle('twin-chat-started', hasMessages);
  };

  const watchTextarea = (area) => {
    if (area.dataset.twinWatched) return;
    area.dataset.twinWatched = '1';
    let wasDisabled = area.disabled || area.readOnly;
    new MutationObserver(() => {
      const isDisabled = area.disabled || area.readOnly;
      if (wasDisabled && !isDisabled) area.focus();
      wasDisabled = isDisabled;
    }).observe(area, { attributes: true, attributeFilter: ['disabled', 'readonly'] });
  };

  const scan = () => {
    document.querySelectorAll('textarea').forEach(watchTextarea);
    syncStarterState();
  };

  setTimeout(scan, 400);
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}
"""


def profile_header_html(name: str = PROFILE["name"], headline: str = PROFILE["headline"], avatar_url: str = PROFILE["avatar_url"]) -> str:
    return f"""
    <div class="twin-profile-header">
      <div class="twin-avatar-wrap">
        <img class="twin-avatar" src="{avatar_url}" alt="{name}" />
      </div>
      <h2 class="twin-name">{name}</h2>
      <p class="twin-bio">{headline}</p>
    </div>
    """


def build_demo(reply_fn):
    with gr.Blocks(css=CSS, js=JS) as demo:
        has_started = gr.State(False)

        gr.HTML(profile_header_html())
        chatbot = gr.Chatbot(type="messages", show_label=False)

        with gr.Group(visible=True, elem_classes=["twin-starter-wrap"]) as starter_group:
            gr.HTML('<div class="twin-starter-label">Suggested questions</div>')
            with gr.Row(elem_classes=["twin-starter-grid"]):
                starter_btns = [
                    gr.Button(text, elem_classes=["twin-starter-btn"])
                    for text in EXAMPLES
                ]

        with gr.Row(elem_classes=["input-row"]):
            msg = gr.Textbox(
                placeholder="Ask me anything...",
                show_label=False,
                scale=8,
                autofocus=True,
            )
            send = gr.Button("Send", variant="primary", scale=1)

        def submit_message(user_message, history):
            user_message = (user_message or "").strip()
            if not user_message:
                return "", history, gr.update()
            history = list(history or [])
            history.append({"role": "user", "content": user_message})
            assistant_reply = reply_fn(user_message, history)
            history.append({"role": "assistant", "content": assistant_reply})
            return "", history, gr.update(visible=False)

        msg.submit(submit_message, [msg, chatbot], [msg, chatbot, starter_group])
        send.click(submit_message, [msg, chatbot], [msg, chatbot, starter_group])

        for btn in starter_btns:
            btn.click(
                lambda text=btn.value: text,
                outputs=msg,
            ).then(
                submit_message,
                [msg, chatbot],
                [msg, chatbot, starter_group],
            )

    return demo