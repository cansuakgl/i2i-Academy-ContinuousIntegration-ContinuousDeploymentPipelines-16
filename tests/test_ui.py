import os

from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.options import Options as EdgeOptions
from selenium.webdriver.edge.service import Service as EdgeService


def test_saucedemo_homepage_loads():
    browser_name = os.getenv("SELENIUM_BROWSER", "edge").lower()

    if browser_name == "chrome":
        options = ChromeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        browser_binary = os.getenv("BROWSER_BINARY_PATH")
        driver_path = os.getenv("CHROMEDRIVER_PATH")

        if browser_binary:
            options.binary_location = browser_binary

        service = ChromeService(executable_path=driver_path) if driver_path else ChromeService()
        driver = webdriver.Chrome(service=service, options=options)
    else:
        options = EdgeOptions()
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        browser_binary = os.getenv(
            "EDGE_BINARY_PATH",
            r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        )
        driver_path = os.getenv(
            "MSEDGEDRIVER_PATH",
            r"C:\Program Files\msedgedriver\msedgedriver.exe",
        )

        if browser_binary:
            options.binary_location = browser_binary

        service = EdgeService(executable_path=driver_path)
        driver = webdriver.Edge(service=service, options=options)

    try:
        driver.get("https://www.saucedemo.com/")
        assert driver.title == "Swag Labs"
    finally:
        driver.quit()
