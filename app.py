"""
Flask application for generating website screenshots using ScreenshotBase API.
"""
import logging
import os
from urllib.parse import urlparse

import requests
from dotenv import load_dotenv
from flask import Flask, flash, render_template, request, url_for

# Load environment variables from .env file
load_dotenv()

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize Flask app
app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'dev-secret-key-change-in-production')

# Configuration
API_KEY = os.getenv('SCREENSHOTBASE_API_KEY')
SCREENSHOT_BASE_ENDPOINT = "https://api.screenshotbase.com/v1/take"
REQUEST_TIMEOUT = 30


def is_valid_url(url: str) -> bool:
    """
    Validate if the provided string is a valid URL.
    
    Args:
        url: The URL string to validate
        
    Returns:
        True if valid URL, False otherwise
    """
    try:
        result = urlparse(url)
        return all([result.scheme in ('http', 'https'), result.netloc])
    except Exception:
        return False


@app.route('/', methods=['GET', 'POST'])
def home():
    """Handle the main route for screenshot generation."""
    screenshot_url = None
    error_message = None

    if request.method == 'POST':
        target_url = request.form.get('url', '').strip()

        # Validate API key
        if not API_KEY:
            logger.error("API key not found in environment variables")
            flash('API key not configured. Please set SCREENSHOTBASE_API_KEY in your .env file.', 'error')
            return render_template('index.html', screenshot=screenshot_url, error=error_message)

        # Validate URL input
        if not target_url:
            flash('Please enter a URL.', 'error')
            return render_template('index.html', screenshot=screenshot_url, error=error_message)

        if not is_valid_url(target_url):
            flash('Please enter a valid URL (must start with http:// or https://).', 'error')
            return render_template('index.html', screenshot=screenshot_url, error=error_message)

        # Prepare API request
        params = {"url": target_url}
        headers = {"apikey": API_KEY}

        try:
            logger.info(f"Requesting screenshot for URL: {target_url}")
            response = requests.get(
                SCREENSHOT_BASE_ENDPOINT,
                headers=headers,
                params=params,
                timeout=REQUEST_TIMEOUT
            )
            logger.info(f"Response status code: {response.status_code}")

            if response.status_code == 200:
                # Ensure static directory exists
                static_dir = os.path.join(app.root_path, 'static')
                os.makedirs(static_dir, exist_ok=True)

                # Save screenshot
                image_path = os.path.join(static_dir, 'screenshot.png')
                with open(image_path, 'wb') as f:
                    f.write(response.content)

                # Use url_for to generate proper static URL
                screenshot_url = url_for('static', filename='screenshot.png')
                logger.info("Screenshot saved successfully")
                flash('Screenshot captured successfully!', 'success')
            else:
                error_msg = f"API returned error: {response.status_code}"
                if response.text:
                    error_msg += f" - {response.text[:200]}"
                logger.error(error_msg)
                flash(f'Failed to capture screenshot. Error: {response.status_code}', 'error')

        except requests.Timeout:
            logger.error("Request timed out")
            flash('Request timed out. Please try again.', 'error')
        except requests.RequestException as e:
            logger.error(f"Error fetching screenshot: {e}")
            flash(f'Error fetching screenshot: {str(e)}', 'error')
        except Exception as e:
            logger.error(f"Unexpected error: {e}")
            flash('An unexpected error occurred. Please try again.', 'error')

    return render_template('index.html', screenshot=screenshot_url, error=error_message)


if __name__ == '__main__':
    # Get debug mode from environment, default to False for production
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug_mode, host='0.0.0.0', port=5000)
