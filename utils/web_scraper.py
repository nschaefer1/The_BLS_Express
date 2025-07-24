
import time
from selenium import webdriver
from selenium.webdriver.common.by import By


def scrape_pre_content(url):

    try:
        content = ''
        driver = webdriver.Chrome()
        driver.get(url)
        time.sleep(5)

        pre_blocks = driver.find_elements(By.TAG_NAME, 'pre')
        for block in pre_blocks:
            raw_text = block.get_attribute('textContent')
            content += raw_text + '\n'
        driver.quit()

        return content

    except Exception as e:
        print(f'Error fetching URL: {e}')
        return None
