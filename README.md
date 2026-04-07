# Flask AWS Demo

A simple Flask application deployed on AWS EC2, demonstrating a flexible static file serving method using an environment variable.

## Live Demo

The app is currently running at:  
[http://32.236.46.208:5000/](http://32.236.46.208:5000/)

## Project Structure
flask-aws-demo/
├── app.py
├── requirements.txt
├── .gitignore
├── README.md
├── templates/
│   └── index.html
└── static/
    ├── css/
    │   └── style.css
    └── js/
        └── script.js


## Local Setup

Follow these steps to run the app on your local machine.

### Prerequisites

- Python 3.7+
- pip

### Installation

1. **Clone the repository** (if you have it) or copy the files to your local directory.

2. **Create a virtual environment** (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate

3. **Install dependencies:**
pip install -r requirements.txt

4. **Set the STATIC_BASE environment variable (optional – defaults to /static):**
Linux/macOS:

bash
export STATIC_BASE=/static
Windows (Command Prompt):

set STATIC_BASE=/static
Windows (PowerShell):

powershell
$env:STATIC_BASE="/static"
If you don’t set this variable, the app will use /static as the default.

5. **Run the Flask application:**
python app.py

6. Open your browser and go to http://127.0.0.1:5000.
