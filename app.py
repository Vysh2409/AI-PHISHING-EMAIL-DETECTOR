import gradio as gr
from transformers import pipeline

# Load model
classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base"
)

def detect_phishing(email_text):
    if not email_text.strip():
        return "❌ Please enter email content."

    phishing_keywords = [
        "account", "bank", "verify", "password",
        "login", "update", "click", "urgent", "confirm"
    ]

    email_lower = email_text.lower()
    keyword_found = any(word in email_lower for word in phishing_keywords)

    result = classifier(email_text[:512])[0]
    score = result["score"]

    if keyword_found:
        return f"⚠️ Phishing Detected\nConfidence: {score:.2f}"
    else:
        return f"✅ Safe Email\nConfidence: {score:.2f}"

with gr.Blocks() as demo:
    gr.Markdown("# 🧠 AI-Powered Phishing Email Detector")
    gr.Markdown(
        "This application detects phishing emails using AI and keyword analysis."
    )

    email_input = gr.Textbox(
        lines=10,
        label="Paste Email Content",
        placeholder="Paste the email text here..."
    )

    output = gr.Textbox(label="Result")

    analyze_btn = gr.Button("Analyze Email")

    analyze_btn.click(
        fn=detect_phishing,
        inputs=email_input,
        outputs=output
    )

if __name__ == "__main__":
    demo.launch()
