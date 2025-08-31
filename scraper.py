from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
import time


def scrape_ticket_attributes():
    # Setup Chrome driver
    options = webdriver.ChromeOptions()
    options.add_argument('--headless')  # run in background
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    url = "https://api.freshservice.com/#ticket_attributes"
    driver.get(url)

    # Wait for page to load dynamic content
    time.sleep(5)

    # Attempt to find the ticket attributes section (adjust selector as needed)
    try:
        element = driver.find_element(By.XPATH, "//*[contains(text(),'Ticket Attributes')]")
        # Scroll into view
        driver.execute_script("arguments[0].scrollIntoView();", element)
        time.sleep(1)

        # Get the parent element or next sibling that contains the content
        content_element = element.find_element(By.XPATH, "./following-sibling::*[1]")
        text_content = content_element.text

        # Save text content to file
        with open("api_ticket_attributes.txt", "w", encoding="utf-8") as f:
            f.write(text_content)

        print("Scraping succeeded, content saved.")
    except Exception as e:
        print("Could not find the ticket attributes section:", e)
    finally:
        driver.quit()


if __name__ == "__main__":
    scrape_ticket_attributes()
