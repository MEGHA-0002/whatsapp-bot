# -------------------- IMPORTS --------------------
import json
import time
from datetime import datetime
import pyperclip


from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


# FETCH TODAY'S BIRTHDAYS 
def get_today_birthdays():
    today = datetime.today().strftime("%m-%d")
    today_names = []

    with open("birthdays.json", "r", encoding="utf-8") as file:
        data = json.load(file)

    for person in data:
        person_date = person["date"].strip()
        person_name = person["name"].strip()

        if person_date == today:
            today_names.append(person_name)

    return today_names


#  OPEN WHATSAPP WEB 
def open_whatsapp():
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")

    options.add_argument(
        r"--user-data-dir=C:\Users\megha\selenium_whatsapp_profile"
    )

    options.add_argument("--profile-directory=Default")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    driver.get("https://web.whatsapp.com/")
    print("⏳ Waiting for WhatsApp Web to load / QR scan...")
    time.sleep(45)  

    return driver


#  OPEN CHAT 
def open_chat(driver, name):
    # Search box
    search_box = driver.find_element(
        By.XPATH, "//div[@contenteditable='true' and @role='textbox']"
    )
    search_box.click()
    search_box.clear()
    search_box.send_keys(name)
    time.sleep(2)

    
    chat = driver.find_element(
        By.XPATH, f"//span[@title='{name}']"
    )
    chat.click()
    time.sleep(2)


#  SEND MESSAGE 
def send_message(driver, name):
    wait = WebDriverWait(driver, 20)

    message_box = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//footer//div[@contenteditable='true']")
        )
    )

    message = f"🎉 Happy Birthday {name}! 🎂💖"

    # Copy message to clipboard
    pyperclip.copy(message)

    # Focus message box
    message_box.click()
    time.sleep(0.5)

    # Paste message 
    message_box.send_keys(Keys.CONTROL, "v")
    time.sleep(0.5)

    # Send message
    message_box.send_keys(Keys.ENTER)

#  MAIN 
def main():
    birthday_names = get_today_birthdays()

    if not birthday_names:
        print(" No birthdays today.")
        return

    driver = open_whatsapp()

    for name in birthday_names:
        try:
            open_chat(driver, name)
            send_message(driver, name)
            print(f" Message sent to {name}")
            time.sleep(5)   # human-like delay
        except Exception as e:
            print(f" Failed for {name}: {e}")

    print("Birthday task completed.")



if __name__ == "__main__":
    main()
    input("Press ENTER to close the browser...")

