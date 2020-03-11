from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from config.settings import BROWSER, IMPLICIT_WAIT

def get_driver():
    if BROWSER.lower() == "chrome":
        options = Options()
        options.add_argument("--start-maximized")
        service = Service()  # assumes chromedriver is in PATH
        driver = webdriver.Chrome(service=service, options=options)
    else:
        raise Exception("Currently only Chrome is supported")
    
    driver.implicitly_wait(IMPLICIT_WAIT)
    return driver
