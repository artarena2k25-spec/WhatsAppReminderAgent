from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import time

def open_whatsapp():
    options = Options()
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--remote-debugging-port=9222")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.get("https://web.whatsapp.com")

    print("WhatsApp Web loading... QR scan karo")
    time.sleep(40)

    return driver

def get_last_message(driver):
    chats = driver.find_elements(By.CLASS_NAME, "_ak8q")
    chats[0].click()
    time.sleep(2)

    messages = driver.find_elements(By.CLASS_NAME, "_akbu")
    return messages[-1].text
