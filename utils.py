# utils.py (updated for openai>=1.0.0)
import os
import time
from dotenv import load_dotenv
from jinja2 import Template

# New OpenAI SDK usage
from openai import OpenAI

load_dotenv()  # loads .env into environment variables

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    # allow running in a dry-run mode if you prefer, but we'll raise for clarity
    raise RuntimeError("OPENAI_API_KEY not found in environment (.env)")

# create client (it reads api_key from environment by default)
client = OpenAI(api_key=OPENAI_API_KEY)

def render_email_template(template_str: str, context: dict) -> str:
    tpl = Template(template_str)
    return tpl.render(**context)

def _openai_with_retry(instructions: str = None, messages: list | None = None,
                       model: str = "gpt-3.5-turbo", max_retries: int = 3, backoff: float = 1.0):
    """
    Use the Responses API. You can either pass `instructions` (top-level guide)
    and/or `messages` (a list of {'role':..., 'content':...}) as the `input`.
    """
    # Build input for the Responses API. The Responses API accepts `input` as a string
    # or an array of messages (each with role & content). We'll prefer `messages` when available.
    if messages:
        api_input = messages
    else:
        # if only instructions provided, give it as a single user message
        api_input = [{"role": "user", "content": instructions or ""}]

    for attempt in range(1, max_retries + 1):
        try:
            resp = client.responses.create(
                model=model,
                input=api_input,
                # you can tune temperature, max_tokens etc via top_level arguments if desired:
                temperature=0.7,
                max_output_tokens=600,
            )
            return resp
        except Exception as e:
            if attempt == max_retries:
                raise
            time.sleep(backoff * attempt)

def generate_cold_email(candidate_name: str,
                        recipient_name: str,
                        company: str,
                        role: str,
                        tone: str,
                        custom_template: str = None) -> str:
    """
    Generate a cold email using the Responses API.
    Returns the assistant text (string).
    """
    # load default template if needed
    if not custom_template:
        with open("templates/email_template.txt", "r", encoding="utf-8") as f:
            custom_template = f.read()

    prompt_text = render_email_template(custom_template, {
        "candidate_name": candidate_name,
        "recipient_name": recipient_name,
        "company": company,
        "role": role,
        "tone": tone
    })

    # Build a messages array similar to the old chat format
    messages = [
        {"role": "system", "content":
            "You are an expert copywriter specialized in short professional outreach emails. "
            "Given the user's prompt, produce a concise cold email with subject and body. "
            "Do not include any safety warnings or meta commentary—only give the subject and the email body."
        },
        {"role": "user", "content": prompt_text}
    ]

    # Call the API
    response = _openai_with_retry(messages=messages, model="gpt-3.5-turbo")

    # The Responses API returns output in different fields; try the convenient helpers:
    # 1) response.output_text is a concatenation of textual outputs (if available)
    # 2) fallback: response.output -> navigate to text content
    assistant_text = None
    if hasattr(response, "output_text") and response.output_text:
        assistant_text = response.output_text.strip()
    else:
        # try to parse response.output which is an array of content blocks
        try:
            outs = response.output
            # find text pieces in outputs
            parts = []
            for item in outs:
                # each item may contain 'content' which is a list of dicts
                content = item.get("content", [])
                for block in content:
                    if block.get("type") == "output_text":
                        parts.append(block.get("text", ""))
            assistant_text = "\n".join(p.strip() for p in parts).strip()
        except Exception:
            assistant_text = str(response)

    return assistant_text
