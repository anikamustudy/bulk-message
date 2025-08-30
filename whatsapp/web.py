import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

class WhatsAppClient:
    def __init__(self, user_data_dir, profile_dir,
                 xpath_input, xpath_send_btn, xpath_attach, xpath_file_input,
                 xpath_caption, xpath_send_media):
        chrome_options = Options()
        chrome_options.add_argument("--disable-extensions")
        chrome_options.add_argument(f"--user-data-dir={user_data_dir}")
        chrome_options.add_argument(f"--profile-directory={profile_dir}")

        self.driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()),
                                       options=chrome_options)
        self.driver.maximize_window()
        self.xpath_input = xpath_input
        self.xpath_send_btn = xpath_send_btn
        self.xpath_attach = xpath_attach
        self.xpath_file_input = xpath_file_input
        self.xpath_caption = xpath_caption
        self.xpath_send_media = xpath_send_media

    def ensure_whatsapp_open(self):
        time.sleep(3)
        for handle in self.driver.window_handles:
            self.driver.switch_to.window(handle)
            if "web.whatsapp.com" in self.driver.current_url:
                return
        self.driver.execute_script("window.open('');")
        self.driver.switch_to.window(self.driver.window_handles[-1])
        self.driver.get("https://web.whatsapp.com")

    def wait_login(self, wait_seconds=10):
        print("Open WhatsApp Web. Scan the QR code if needed.")
        time.sleep(wait_seconds)
        input("Press Enter after WhatsApp Web is logged in and chats are visible... ")

    def send_text(self, phone, message):
        self.driver.get(f"https://web.whatsapp.com/send?phone={phone}&text={message}")
        try:
            input_box = WebDriverWait(self.driver, 30).until(
                EC.presence_of_element_located((By.XPATH, self.xpath_input))
            )
            # optional: input_box.clear()  # sometimes clearing removes the prefilled text
            input_box.send_keys("")  # ensure focus

            send_btn = WebDriverWait(self.driver, 15).until(
                EC.element_to_be_clickable((By.XPATH, self.xpath_send_btn))
            )
            send_btn.click()
            print(f"[OK] Sent text to {phone}")
            time.sleep(3)
            return True
        except Exception as e:
            print(f"[ERR] Text send failed for {phone}: {e}")
            return False

    def send_media(self, phone, file_path, caption=None):
        self.driver.get(f"https://web.whatsapp.com/send?phone={phone}")
        try:
            attach_btn = WebDriverWait(self.driver, 30).until(
                EC.element_to_be_clickable((By.XPATH, self.xpath_attach))
            )
            attach_btn.click()

            file_input = WebDriverWait(self.driver, 30).until(
                EC.presence_of_element_located((By.XPATH, self.xpath_file_input))
            )
            file_input.send_keys(file_path)
            time.sleep(3)

            if caption:
                caption_box = WebDriverWait(self.driver, 30).until(
                    EC.presence_of_element_located((By.XPATH, self.xpath_caption))
                )
                caption_box.send_keys(caption)

            send_btn = WebDriverWait(self.driver, 30).until(
                EC.element_to_be_clickable((By.XPATH, self.xpath_send_media))
            )
            send_btn.click()
            print(f"[OK] Sent media to {phone}")
            time.sleep(5)
            return True
        except Exception as e:
            print(f"[ERR] Media send failed for {phone}: {e}")
            return False

    def close(self):
        self.driver.quit()
