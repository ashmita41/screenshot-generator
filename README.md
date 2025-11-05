# Website Screenshot Generator

A Flask web application that generates screenshots of websites using the ScreenshotBase API.

## Features

- Clean, modern UI with Bootstrap 5
- URL validation
- Comprehensive error handling
- Flash messages for user feedback
- Responsive design
- Proper logging

## Prerequisites

- Python 3.7 or higher
- ScreenshotBase API key ([Get one here](https://screenshotbase.com))

## Installation

1. Clone or download this repository

2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file in the root directory:
   ```env
   SCREENSHOTBASE_API_KEY=your_api_key_here
   FLASK_DEBUG=True
   SECRET_KEY=your_secret_key_here_change_in_production
   ```

## Usage

1. Make sure your virtual environment is activated

2. Run the application:
   ```bash
   python app.py
   ```

3. Open your browser and navigate to `http://localhost:5000`

4. Enter a website URL (must start with `http://` or `https://`) and click "Capture Screenshot"

## Configuration

Environment variables (set in `.env` file):

- `SCREENSHOTBASE_API_KEY`: Your ScreenshotBase API key (required)
- `FLASK_DEBUG`: Set to `True` for development, `False` for production (default: `False`)
- `SECRET_KEY`: Secret key for Flask sessions (required for production)

## Project Structure

```
screenshot-generator/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .gitignore            # Git ignore rules
├── README.md             # This file
├── static/               # Static files (screenshots saved here)
│   └── screenshot.png
└── templates/            # HTML templates
    └── index.html
```

## Troubleshooting

### Screenshot not displaying
- Check that the `static` directory exists
- Verify your API key is correct
- Check the browser console for errors
- Review the Flask logs for error messages

### API errors
- Ensure your ScreenshotBase API key is valid
- Check your internet connection
- Verify the target URL is accessible

## License

This project is open source and available for personal use.

