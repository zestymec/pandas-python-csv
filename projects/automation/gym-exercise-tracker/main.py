import os
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    NoSuchElementException,
    TimeoutException,
    ElementClickInterceptedException,
)

USER_EMAIL = os.getenv("GYM_USER_EMAIL")
USER_PASSWORD = os.getenv("GYM_USER_PASSWORD")
if not USER_EMAIL or not USER_PASSWORD:
    raise RuntimeError(
        "Set GYM_USER_EMAIL and GYM_USER_PASSWORD before running gym-exercise-tracker."
    )

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

current_dir = os.path.dirname(os.path.abspath(__file__))
profile_path = os.path.join(current_dir, "chrome_profile")
chrome_options.add_argument(f"--user-data-dir={profile_path}")

driver = webdriver.Chrome(options=chrome_options)
driver.maximize_window()

wait = WebDriverWait(driver, 10)

GYM_URL = "https://appbrewery.github.io/gym/"
print(f"Step 1: Navigating to {GYM_URL}...")
driver.get(GYM_URL)

print("Step 2: Attempting automated login...")
try:
    nav_login_buttons = driver.find_elements(
        By.XPATH,
        "//button[contains(text(), 'Login')] | //a[contains(text(), 'Login')] | //*[@id='login-button']"
    )
    if nav_login_buttons and nav_login_buttons[0].is_displayed():
        nav_login_buttons[0].click()
        time.sleep(1)

    email_field = wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "input[type='email'], #login-email, input[name='email']")
        )
    )
    email_field.clear()
    email_field.send_keys(USER_EMAIL)

    password_field = driver.find_element(
        By.CSS_SELECTOR, "input[type='password'], #login-password, input[name='password']"
    )
    password_field.clear()
    password_field.send_keys(USER_PASSWORD)

    submit_btn = driver.find_element(
        By.XPATH,
        "//button[@type='submit'] | //button[contains(text(), 'Sign In')] | //button[contains(text(), 'Log In')] | //*[@id='login-submit']"
    )
    submit_btn.click()
    print("[SUCCESS] Login form submitted!")
    time.sleep(2)

except (TimeoutException, NoSuchElementException):
    print("[INFO] Already logged in or login form not displayed. Continuing to schedule...")

print("\nStep 9: Waiting for schedule to fully load with network resilience...")
try:
    wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "div[id^='class-card-'], .class-card, div[id^='day-group-'], #schedule-page")
        )
    )
except TimeoutException:
    print("[WARN] Network delay detected. Refreshing page...")
    driver.refresh()
    wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "div[id^='class-card-'], .class-card, div[id^='day-group-']")
        )
    )

classes_booked_count = 0
already_booked_count = 0
skipped_classes_count = 0

TARGET_DAYS = ["Tue", "Thu"]
print(f"Step 3 & 6: Looking for upcoming classes on: {', '.join(TARGET_DAYS)}...")

class_cards = driver.find_elements(By.CSS_SELECTOR, "div[id^='class-card-'], .class-card")
print(f"Found {len(class_cards)} total class cards on schedule.")

for card in class_cards:
    try:
        day_name = ""
        try:
            day_group = card.find_element(By.XPATH, "ancestor::div[starts-with(@id, 'day-group-')]")
            heading = day_group.find_element(By.CSS_SELECTOR, "h2, h3, .day-heading")
            day_name = heading.text.strip()
        except NoSuchElementException:
            day_name = card.text

        is_target_day = any(day in day_name for day in TARGET_DAYS)
        if not is_target_day:
            skipped_classes_count += 1
            continue

        try:
            class_title = card.find_element(By.CSS_SELECTOR, "h3, h4, .class-title, strong").text
        except NoSuchElementException:
            class_title = "Workout Session"

        action_button = card.find_element(By.CSS_SELECTOR, "button")
        btn_text = action_button.text.strip().lower()

        is_already_booked = (
            "booked" in btn_text
            or card.get_attribute("data-booked") == "true"
            or not action_button.is_enabled()
        )

        if is_already_booked:
            print(f"  - [ALREADY BOOKED] '{class_title}' on {day_name[:12]}")
            already_booked_count += 1
        else:
            driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", action_button)
            time.sleep(0.3)
            try:
                action_button.click()
            except ElementClickInterceptedException:
                driver.execute_script("arguments[0].click();", action_button)

            print(f"  + [BOOKED SUCCESS] Booked '{class_title}' on {day_name[:12]}!")
            classes_booked_count += 1
            time.sleep(0.5)

    except Exception as e:
        print(f"  ! [ERROR] Issue processing class card: {e}")

print("\n" + "=" * 50)
print("             EXERCISE BOOKING SUMMARY")
print("=" * 50)
print(f"  Newly Booked Classes   : {classes_booked_count}")
print(f"  Already Booked Classes : {already_booked_count}")
print(f"  Skipped (Other Days)   : {skipped_classes_count}")
print("=" * 50 + "\n")

print("Step 7: Verifying bookings on 'My Bookings' page...")
try:
    my_bookings_tab = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[contains(text(), 'My Bookings')] | //button[contains(text(), 'My Bookings')] | //*[@id='nav-my-bookings']")
        )
    )
    my_bookings_tab.click()

    wait.until(
        EC.presence_of_element_located(
            (By.CSS_SELECTOR, "div[id^='booking-card-'], .booking-card, #my-bookings-page")
        )
    )

    confirmed_bookings = driver.find_elements(
        By.CSS_SELECTOR, "div[id^='booking-card-'], .booking-card, .booking-item"
    )
    print(f"[VERIFIED] Found {len(confirmed_bookings)} confirmed booking(s):")
    for idx, item in enumerate(confirmed_bookings, 1):
        clean_text = " | ".join(item.text.splitlines())
        print(f"   {idx}. {clean_text}")

except Exception as e:
    print(f"[NOTE] Could not open 'My Bookings' view: {e}")

print("\nStep 8: Checking for Time Travel QA controls...")
try:
    time_travel_buttons = driver.find_elements(
        By.XPATH,
        "//button[contains(text(), 'Time Travel')] | //*[@id='time-travel-btn'] | //button[contains(text(), '+7 Days')] | //button[contains(text(), '+1 Week')]"
    )
    if time_travel_buttons:
        print("[QA] Time Travel button detected! Fast-forwarding time for QA check...")
        time_travel_buttons[0].click()
        time.sleep(1)
        print("[QA] Time advanced successfully. Schedule updated for the new week.")
    else:
        print("[QA] Time Travel button not visible on current screen.")
except Exception as e:
    print(f"[QA] Time Travel note: {e}")

print("\nAutomation routine completed! Browser remains open for inspection.")
