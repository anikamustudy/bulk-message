import os
from datetime import timedelta
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# ===== Correct Paths =====
# Path to your downloaded ChromeDriver executable
CHROMEDRIVER_PATH = "/home/gyani/Desktop/seminar collection/chromedriver/chromedriver"

# Path to your actual Chrome binary
CHROME_BINARY_PATH = "/usr/bin/chromium-browser"  # Adjust if needed (e.g., /usr/bin/chromium-browser)

# Path to a temporary user data directory to avoid profile conflicts
CHROME_USER_DATA_DIR = "/tmp/chrome-profile"  # Use a writable temp directory
CHROME_PROFILE_DIR = "Default"

# ===== Selenium Setup =====
chrome_options = Options()
chrome_options.add_argument(f"user-data-dir={CHROME_USER_DATA_DIR}")
chrome_options.add_argument(f"profile-directory={CHROME_PROFILE_DIR}")
chrome_options.add_argument("--disable-blink-features=AutomationControlled")
chrome_options.add_argument("--start-maximized")
chrome_options.add_argument("--no-sandbox")
chrome_options.add_argument("--disable-dev-shm-usage")
chrome_options.add_argument("--remote-debugging-port=9222")  # Avoid port conflicts
chrome_options.binary_location = CHROME_BINARY_PATH

service = Service(CHROMEDRIVER_PATH)
driver = webdriver.Chrome(service=service, options=chrome_options)

# Test open
driver.get("https://web.whatsapp.com/")

# Keep the browser open for a while (optional)
# driver.quit()  # Uncomment to close the browser when done