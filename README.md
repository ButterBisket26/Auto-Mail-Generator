# Cold Mail Generator

A simple yet powerful Flask-based web application that generates personalized, high-quality cold emails using the OpenAI API. It allows candidates or outreach professionals to quickly generate custom outreach emails tailored to a target role, company, tone, and template structure.

## 🚀 Features

- **Personalized Generation**: Tailor emails to specific candidates, recipients, companies, and roles.
- **Multiple Tones**: Choose between different writing tones (Professional, Friendly, Concise, Enthusiastic).
- **Customizable Templates**: Override the default prompt template directly from the web interface for fine-tuned output control.
- **Jinja2 Rendering**: Prompt templates dynamically inject your variables prior to calling the AI.
- **Robust Error Handling**: Gracefully handles API errors or missing keys and displays user-friendly flash messages.

## 🛠️ Tech Stack

- **Backend**: Python, Flask
- **Templating**: Jinja2 (HTML templates and email prompt structure)
- **AI Integration**: OpenAI SDK (utilizing the `client.responses` API format)
- **Environment Management**: Python Dotenv

## 📂 Project Structure

```
Cold Mail Generator/
├── app.py                  # Main Flask application entry point
├── utils.py                # OpenAI API integration and utility functions
├── requirements.txt        # Python dependency list
├── .gitignore              # Files excluded from git tracking
├── templates/
│   ├── email_form.html     # User input form for email details
│   ├── result.html         # Screen showing the generated email
│   └── email_template.txt  # Default Jinja2 email prompt structure
└── README.md               # Project documentation
```

## ⚙️ Setup & Installation

Follow these steps to run the application locally:

### 1. Clone & Navigate
If you haven't already, clone the repository or open the project folder:
```bash
cd "Cold Mail Generator"
```

### 2. Create a Virtual Environment
Initialize a virtual environment to manage dependencies:
```bash
python -m venv .venv
```

Activate the virtual environment:
- **Windows (PowerShell)**:
  ```powershell
  .venv\Scripts\Activate.ps1
  ```
- **Windows (CMD)**:
  ```cmd
  .venv\Scripts\activate.bat
  ```
- **macOS/Linux**:
  ```bash
  source .venv/bin/activate
  ```

### 3. Install Dependencies
Install all required libraries using pip:
```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables
Create a file named `.env` in the root directory and add your OpenAI API key:
```env
OPENAI_API_KEY=your_openai_api_key_here
```
> **Note**: Do not commit your `.env` file to public repositories. The `.gitignore` is pre-configured to ignore it.

### 5. Run the Application
Start the Flask development server:
```bash
python app.py
```
The server will run on `http://127.0.0.1:5000/`.

---

## 📖 How to Use

1. Open `http://127.0.0.1:5000/` in your browser.
2. Fill in the input fields:
   - **Your Name**: Candidate or sender's name.
   - **Recipient Name**: Name of the target hiring manager, recruiter, or lead (optional).
   - **Company**: Target company.
   - **Role / reason for outreach**: The position or reason for writing the email.
   - **Tone**: Select a tone suited for your email.
3. (Optional) Provide a custom template to override the default system prompts.
4. Click **Generate** to receive your custom-generated cold email.

---

## 📤 Pushing to GitHub

If you are setting this repository up on GitHub for the first time, follow these steps in your terminal:

1. **Create an empty repository** on GitHub (do *not* initialize with README, `.gitignore`, or License).
2. **Link the remote repository**:
   ```bash
   git remote add origin <YOUR_GITHUB_REPO_URL>
   ```
3. **Push your code**:
   ```bash
   git push -u origin main
   ```
