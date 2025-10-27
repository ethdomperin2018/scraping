import subprocess
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service as ChromeService
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import csv
import os

# Adjust the path to the Chrome executable if necessary
chrome_path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"

command = [
    chrome_path,
    '--remote-debugging-port=1005',
    '--user-data-dir=C:\\chrome\\1005',
    '--password-manager-enabled=false',
    '--disable-popup-blocking',
    '--disable-notifications',
    '--disable-password-manager',
    '--disable-features=SavePasswordBubble',
    '--disable-features=PasswordGeneration',
    '--disable-features=PasswordManager',
    '--incognito',
]

subprocess.Popen(command)

time.sleep(1)

chrome_options = Options()
chrome_options.debugger_address = "127.0.0.1:1005"
chrome_options.add_argument('--log-level=3')
chrome_options.add_argument("--disable-password-manager-reauthentication")
chrome_options.add_argument("--disable-save-password-bubble")
chrome_options.add_argument("--disable-password-generation")
chrome_options.add_argument("--disable-popup-blocking")
chrome_options.add_argument("--disable-notifications")
chrome_options.add_argument("--disable-password-manager")
chrome_options.add_argument("--disable-features=PasswordManager")
chrome_options.add_argument("--disable-features=SavePasswordBubble")
chrome_options.add_argument("--disable-features=PasswordGeneration")
chrome_options.add_argument("--incognito")

driver = webdriver.Chrome(service=ChromeService(ChromeDriverManager().install()), options=chrome_options)

#wait for 10 seconds
wait = WebDriverWait(driver, 5)

#csv file path
csv_file_path = 'fedex_data.csv'

#create csv files
with open(csv_file_path, mode='w', newline='') as file:
  writer = csv.writer(file)
  # Write header row
  writer.writerow(["First Name", "Last Name", "Country Code", "Shipment Number", "Account Number"])

  def logout():
    try:
      user_menu = wait.until(EC.element_to_be_clickable((
        By.CSS_SELECTOR, 
        "button.fdx-sjson-menu-login"
      )))
      user_menu.click()
    except:
      print("Could not find user menu button")

    time.sleep(1)  # Short wait for menu to appear
    # Then attempt logout
    try:
      logout_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@title='LOG OUT']")))  
      logout_button.click()
      time.sleep(1)
    except:
      print("Could not find logout button")

  def find_close_button():
    try:
        close_button = wait.until(EC.element_to_be_clickable((
            By.CSS_SELECTOR, 
            "button.fdx-c-dialog__header__btn-close.fdx-c-button.fdx-c-button--icon.ng-star-inserted"
        )))
        return close_button
    except:
        print("Could not find close button")
        return None

#read credentials from file
with open('fedex.txt', 'r') as file:
  for line in file:
    email, password = line.split(':') #split email and password
    print(email, password)
    # Open the FedEx login page
    driver.get("https://www.fedex.com/secure-login/#/credentials")

    # Find the email and password fields and enter the credentials
    try:
      email_field = wait.until(EC.visibility_of_element_located((By.ID, "username")))
      password_field = wait.until(EC.visibility_of_element_located((By.ID, "password")))
      email_field.clear()
      password_field.clear()
      email_field.send_keys(email)
      password_field.send_keys(password)
    except:
      print("error occured")
    # Submit the login form
    try:    
      login_button = wait.until(EC.visibility_of_element_located((By.XPATH, "//button[@type='submit']")))
      login_button.click()
      time.sleep(3)
    except:
      print("didn't click login button")

    close_button = find_close_button()
    if close_button:
      close_button.click()
      time.sleep(1)

    if not any(keyword in driver.current_url for keyword in ["profile", "location"]):
      print("Login failed")
      continue

    else:
      print("logined successfully")
      
      time.sleep(2)
        # Navigate to contact view page
      driver.get("https://www.fedex.com/profile/en-us/#/contact/edit")

      firstName = wait.until(EC.visibility_of_element_located((By.ID, "firstName")))  # Update ID as needed
      first_name_text = firstName.text if firstName.text else ""
      
      print("First Name:", first_name_text)

      lastName = wait.until(EC.visibility_of_element_located((By.ID, "lastName")))    # Update ID as needed
      last_name_text = lastName.text if lastName.text else ""
      
      print("Last Name:", last_name_text)

      phone_number_element = wait.until(EC.visibility_of_element_located((By.ID, "phnNo")))  # Update ID as needed
      country_code_text = phone_number_element.text.split(" ")[0] if phone_number_element.text else ""
      
      print("Country Code:", country_code_text)

      time.sleep(2)

      driver.get("https://www.fedex.com/shippingplus/en-us/shipments-overview/all-shipments")

      try:
        shipment = wait.until(EC.visibility_of_element_located((
          By.XPATH, 
          "//span[contains(@class, 'fdx-u-fontweight--bold') and contains(@class, 'fdx-u-text-truncate') and contains(@class, 'ng-star-inserted')]"
        )))
        ship_number_text = shipment.text.split(" ")[0] if shipment.text else ""
      except:
        ship_number_text = ""
      
      print("Shipment Number:", ship_number_text)

      time.sleep(2)

      driver.get("https://www.fedex.com/apps/myprofile/accountmanagement/?locale=en_US&cntry_code=us&wpro=true")

      try:
        account_number = wait.until(EC.visibility_of_element_located((
          By.XPATH, 
          "//table[@id='tableContents']//td[2]"
        )))
        account_number_text = account_number.text if account_number.text else ""
      except:
        account_number_text = ""

      print("Account Number:", account_number_text)

      # Save data to CSV file
      with open(csv_file_path, mode='a', newline='') as file:
        writer = csv.writer(file)
        if first_name_text == "" and last_name_text == "" and country_code_text == "" and ship_number_text == "" and account_number_text == "":
          continue
        else:
          writer.writerow([first_name_text, last_name_text, country_code_text, ship_number_text, account_number_text])
          print("saved")

      # First click on the user menu button
      logout()

# Close the browser after completing tasks
driver.quit()
