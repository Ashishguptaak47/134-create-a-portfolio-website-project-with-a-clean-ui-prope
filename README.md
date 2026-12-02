# Developer Portfolio Website

A modern, clean, and responsive Developer Portfolio Website built using Flask, HTML5, CSS3, and JavaScript.

## Features
- **Clean UI & Responsive Design**: Seamless layout across mobile, tablet, and desktop.
- **Dark/Light Mode**: Dynamic theme switching saved in local storage.
- **Interactive Projects Gallery**: Filter projects dynamically by category.
- **RESTful API Endpoints**: Fetch projects asynchronously and process contact form submissions.
- **Message Persistence**: Contact messages stored safely in `messages.json`.
- **Comprehensive Unit Tests**: Full test suite built with `pytest`.

## Project Structure
```text
├── app/
│   ├── __init__.py
│   ├── data.py
│   └── routes.py
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
├── templates/
│   └── index.html
├── tests/
│   └── test_main.py
├── .gitignore
├── main.py
├── README.md
└── requirements.txt
```

## Quick Start

1. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

2. **Run Application**:
   ```bash
   python main.py
   ```
   Open `http://127.0.0.1:5000` in your web browser.

3. **Run Unit Tests**:
   ```bash
   pytest
   ```
