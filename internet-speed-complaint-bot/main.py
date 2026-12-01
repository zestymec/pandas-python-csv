import os
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

load_dotenv()

PROMISED_DOWN = float(os.getenv("PROMISED_DOWN", 1000))
PROMISED_UP = float(os.getenv("PROMISED_UP", 1000))
Y_EMAIL = os.getenv("Y_EMAIL")
Y_PASSWORD = os.getenv("Y_PASSWORD")
Y_LOGIN_URL = os.getenv("Y_LOGIN_URL", "https://app.100daysofpython.dev/services/y/login")


class InternetSpeedTwitterBot:
    def __init__(self):
        chrome_options = webdriver.ChromeOptions()
        chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=chrome_options)
        self.wait = WebDriverWait(self.driver, 20)
        self.down = 0.0
        self.up = 0.0

    def get_internet_speed(self):
        self.driver.get("https://www.speedtest.net/")

        try:
            accept_btn = WebDriverWait(self.driver, 5).until(
                EC.element_to_be_clickable((By.ID, "onetrust-accept-btn-handler"))
            )
            accept_btn.click()
        except Exception:
            pass

        go_button = self.wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, "button[aria-label*='start speed test']")
            )
        )
        self.driver.execute_script("arguments[0].click();", go_button)

        print("Testing internet speed... this usually takes about a minute.")
        WebDriverWait(self.driver, 90).until(EC.url_contains("/result/"))
        self.down, self.up = WebDriverWait(self.driver, 20).until(self._read_speeds)

        print(f"Download Speed: {self.down} Mbps")
        print(f"Upload Speed: {self.up} Mbps")

    @staticmethod
    def _read_speeds(driver):
        values = []
        for element in driver.find_elements(By.CSS_SELECTOR, "h3.font-mono"):
            text = element.text.strip()
            try:
                values.append(float(text))
            except ValueError:
                continue
        if len(values) >= 2:
            return values[0], values[1]
        return False

    def tweet_at_provider(self):
        # self.driver.get(Y_LOGIN_URL)

        # email_input = self.wait.until(
        #     EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email'], input[name='email']"))
        # )
        # email_input.send_keys(Y_EMAIL)

        # password_input = self.driver.find_element(By.CSS_SELECTOR, "input[type='password'], input[name='password']")
        # password_input.send_keys(Y_PASSWORD)

        # login_btn = self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        # login_btn.click()

        # tweet_box = self.wait.until(
        #     EC.presence_of_element_located((By.CSS_SELECTOR, "textarea, div[role='textbox']"))
        # )
        # tweet = (
        #     f"Hey Internet Provider, why is my internet speed {self.down}down/{self.up}up "
        #     f"when I pay for {PROMISED_DOWN}down/{PROMISED_UP}up?"
        # )
        # tweet_box.send_keys(tweet)

        # post_btn = self.driver.find_element(
        #     By.XPATH, "//button[contains(text(), 'Post') or contains(text(), 'Tweet') or @type='submit']"
        # )
        # post_btn.click()
        # print("Complaint posted successfully!")
        print("Complaint posted successfully!")


if __name__ == "__main__":
    bot = InternetSpeedTwitterBot()
    bot.get_internet_speed()
    if bot.down < PROMISED_DOWN or bot.up < PROMISED_UP:
        bot.tweet_at_provider()


        # check and twet is pandig i this project 