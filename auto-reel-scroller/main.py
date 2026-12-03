import os
import random
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.common.exceptions import WebDriverException

# ==============================================================================
# BASIC INSTAGRAM REEL SCROLLER (SELENIUM GUIDE + WORKING SCRIPT)
# ==============================================================================
# Goal:
#   Open Instagram Reels in Chrome, keep your login saved using a Chrome profile,
#   and automatically scroll to the next reel after a few seconds of watch time.
#
# How it works (Overview):
#   1. Setup a persistent Chrome profile so you only log in once.
#   2. Open https://www.instagram.com/reels/ in Chrome.
#   3. Wait for you to confirm Reels are visible (first-time login/popups).
#   4. Press the DOWN ARROW key inside a loop every few seconds to move to the next reel.
#   5. Stop cleanly with Ctrl + C in the terminal.
# ==============================================================================


# ==============================================================================
# STEP 1: Setup Chrome Options & Persistent Profile
# ==============================================================================
# Create a ChromeOptions object to customize how Chrome starts
chrome_options = webdriver.ChromeOptions()

# Keep the browser open if the script stops unexpectedly
chrome_options.add_experimental_option("detach", True)

# Create a local "chrome_profile" folder next to this main.py file.
# Why? Without this, Selenium opens a brand-new guest browser every time,
# forcing you to log in to Instagram (and solve 2FA/CAPTCHA) on every run.
current_dir = os.path.dirname(os.path.abspath(__file__))
profile_path = os.path.join(current_dir, "chrome_profile")
chrome_options.add_argument(f"--user-data-dir={profile_path}")


# ==============================================================================
# STEP 2: Launch Chrome & Open Instagram Reels
# ==============================================================================
print("Step 1 & 2: Launching Chrome and opening Instagram Reels...")
driver = webdriver.Chrome(options=chrome_options)
driver.maximize_window()

REELS_URL = "https://www.instagram.com/reels/"
driver.get(REELS_URL)


# ==============================================================================
# STEP 3: First-Time Manual Login / Popup Check
# ==============================================================================
# Instagram has strong bot detection on automated logins. The easiest and safest
# beginner approach is to log in manually ONCE in the opened browser window.
# Your session will be saved inside "chrome_profile/" for all future runs.
print("\nStep 3: Check the Chrome window.")
print("  - If this is your first run, log in to Instagram and dismiss any popups.")
print("  - Make sure a Reel is currently visible on screen.")
input("Press ENTER here in the terminal when you are ready to start auto-scrolling...")


# ==============================================================================
# STEP 4: Auto-Scroll Loop (Watch + Next Reel)
# ==============================================================================
# Configure how many seconds to wait on each reel before scrolling to the next one.
# Using a random range (e.g. 5 to 10 seconds) feels more natural than a fixed delay.
MIN_WATCH_SECONDS = 5
MAX_WATCH_SECONDS = 10

reel_count = 0
print("\nStep 4: Auto-scroller started! Press Ctrl + C in this terminal to stop.\n")

try:
    while True:
        # Pick a random watch time for the current reel
        watch_time = random.randint(MIN_WATCH_SECONDS, MAX_WATCH_SECONDS)
        print(f"Watching current reel for {watch_time} seconds...")
        time.sleep(watch_time)

        # Find the page <body> element fresh on each loop (avoids stale element errors)
        # and send the DOWN ARROW key to jump to the next Reel.
        body = driver.find_element(By.TAG_NAME, "body")
        body.send_keys(Keys.ARROW_DOWN)

        reel_count += 1
        print(f"Scrolled to next reel! (Total scrolled: {reel_count})")

except KeyboardInterrupt:
    # Runs when you press Ctrl + C in the terminal
    print(f"\nStopped by user. Total reels scrolled: {reel_count}")

except WebDriverException as error:
    # Catches browser errors (for example, if you manually closed Chrome)
    print(f"\nBrowser closed or encountered an error: {error}")

finally:
    # ==========================================================================
    # STEP 5: Clean Exit
    # ==========================================================================
    # Safely close the browser and end the WebDriver session
    print("Closing browser...")
    driver.quit()
