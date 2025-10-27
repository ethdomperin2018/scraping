from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.proxy import Proxy, ProxyType
# from selenium.webdriver.common.exceptions import WebDriverException
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import random
import time

# e6f07a09b4963e43:RNW78Fm5@

def scrape_website(url):
    # List of available proxies
    proxies_list = [
        "res.proxy-seller.com:10000"  # Proxy IP:Port format
    ]
    
    proxy = random.choice(proxies_list)  # Select a random proxy

    # Set up Chrome options
    chrome_options = Options()
    chrome_options.add_argument(f'--proxy-server={proxy}')  # Apply proxy

    # Initialize WebDriver
    driver = None
    try:
        driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)
        driver.maximize_window()
        driver.get(url)

        # Wait instead of using sleep
        time.sleep(1000)  # Replace with WebDriverWait if necessary

        # Your scraping logic here...
        print("Page title:", driver.title)

        return driver  # Return driver for further actions
    except Exception as e:
        print(f"An error occurred: {e}")
        if driver:
            driver.quit()
        return None
    # except WebDriverException as e:
    #     print(f"WebDriver error occurred: {e}")
    #     if driver:
    #         driver.quit()
    #     return None
    except Exception as e:
        print(f"An error occurred: {e}")
        if driver:
            driver.quit()
        return None

url = "https://www.globalplayer.com/podcasts/42KbSh/"
driver = scrape_website(url)

# Close the browser when done
if driver:
    driver.quit()