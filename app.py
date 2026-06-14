# app.py
from flask import Flask, render_template, request, redirect, url_for, flash
from utils import generate_cold_email

app = Flask(__name__)
app.secret_key = "dev-secret"  # for flash messages in development only

@app.route("/", methods=["GET"])
def index():
    return render_template("email_form.html")

@app.route("/generate", methods=["POST"])
def generate():
    candidate_name = request.form.get("candidate_name", "").strip()
    recipient_name = request.form.get("recipient_name", "").strip()
    company = request.form.get("company", "").strip()
    role = request.form.get("role", "").strip()
    tone = request.form.get("tone", "Professional").strip()
    custom_template = request.form.get("custom_template", "").strip() or None

    # Basic validation
    if not candidate_name or not company or not role:
        flash("Please provide your name, company and role/reason for outreach.")
        # Render the form with previous values so user doesn't lose input
        return render_template(
            "email_form.html",
            candidate_name=candidate_name,
            recipient_name=recipient_name,
            company=company,
            role=role,
            tone=tone,
            custom_template=custom_template or ""
        )

    try:
        generated_text = generate_cold_email(
            candidate_name=candidate_name,
            recipient_name=recipient_name,
            company=company,
            role=role,
            tone=tone,
            custom_template=custom_template
        )
    except Exception as e:
        # Show the error and re-render the form with previous inputs
        flash(f"Error generating email: {e}")
        return render_template(
            "email_form.html",
            candidate_name=candidate_name,
            recipient_name=recipient_name,
            company=company,
            role=role,
            tone=tone,
            custom_template=custom_template or ""
        )

    return render_template("result.html", generated_text=generated_text)


if __name__ == "__main__":
    app.run(debug=True, port=5000)
