import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from dotenv import load_dotenv
import os

load_dotenv()
PROMISED_DOWN = os.getenv("PROMISED_DOWN")
PROMISED_UP = os.getenv("PROMISED_UP")
Y_EMAIL = os.getenv("Y_EMAIL")
Y_PASSWORD = os.getenv("Y_PASSWORD")
Y_LOGIN_URL = os.getenv("Y_LOGIN_URL")


class InternetSpeedTwitterBot:
    def __init__(self):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.down = 0
        self.up = 0

    def get_internet_speed(self):
        self.driver.get("https://www.speedtest.net/")
        time.sleep(3)

        # Cookie / privacy popup aaye toh close karein
        try:
            accept_btn = self.driver.find_element(By.ID, "onetrust-accept-btn-handler")
            accept_btn.click()
        except Exception:
            pass

        # "GO" button click karein
        go_button = self.driver.find_element(By.CSS_SELECTOR, ".start-button a")
        go_button.click()

        # Test complete hone ka intezar (45-50 seconds)
        print("Testing internet speed... please wait 50 seconds.")
        time.sleep(50)

        # Download aur Upload speeds ko variables mein save karein
        self.down = float(self.driver.find_element(By.CSS_SELECTOR, ".download-speed").text)
        self.up = float(self.driver.find_element(By.CSS_SELECTOR, ".upload-speed").text)

        print(f"Download Speed: {self.down} Mbps")
        print(f"Upload Speed: {self.up} Mbps")

    def tweet_at_provider(self):
        pass  # Step 4 mein isay complete karenge


if __name__ == "__main__":
    bot = InternetSpeedTwitterBot()
    bot.get_internet_speed()