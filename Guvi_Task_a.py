import threading
from operator import contains
from threading import Thread

import pytest_html
import selenium
import time
from selenium import webdriver
from selenium.webdriver.common.by import By

siteUrl = 'https://www.guvi.in/'

# automation with chrome browser
driver = webdriver.Chrome()
# Get site url for assertion
driver.get(siteUrl)
driver.maximize_window()
# login the application
def login():
    driver.find_element(By.XPATH, "(//button[text()='Login'])[1]").click()
    time.sleep(60)
    driver.find_element(By.ID, "email").send_keys("roopan42@gmail.com")
    driver.find_element(By.ID, "password").send_keys("Test@123")  # invalid password
    driver.find_element(By.ID, "login-btn").click()

def invalidlogin():
    driver.find_element(By.XPATH, "(//button[text()='Login'])[1]").click()
    time.sleep(60)
    driver.find_element(By.ID, "email").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("Test@123")  # invalid password
    driver.find_element(By.ID, "login-btn").click()
# verification after login
# assert 'inventory' in driver.current_url
# print("Login Successful, user is on the inventory page.")

# pytest test case
def test_validlogin():
    login()
    driver.find_element(By.XPATH, "(//div/img[@alt='Profile'])[1]").is_displayed()
    print("Login Successful, user is on the home page.")
    driver.quit()

def test_invalidlogin():
    invalidlogin()
    error_message = driver.find_element(By.XPATH, "//div[contains(text(),'Incorrect')]").text
    assert "Incorrect Email or Password" in error_message
    print("Invalid login test passed, error message displayed as expected.")
    driver.quit()

def test_validateURl():
    driver.find_element(By.XPATH, "(//button[text()='Login'])[1]").click()
    time.sleep(60)
    current_url = driver.current_url
    assert current_url == "https://www.guvi.in/sign-in/?sourceUri=http%3A%2F%2Fwww.guvi.in%2F"
    print("URL validation successful, user is on the sign in page.")
    driver.quit()

def test_usernamefield():
    driver.find_element(By.XPATH, "(//button[text()='Login'])[1]").click()
    time.sleep(60)
    username_field = driver.find_element(By.ID, "email")
    assert username_field.is_displayed(), "Username field is not displayed"
    print("Username field is present on the login page.")
    driver.quit()

def test_passwordfield():
    driver.find_element(By.XPATH, "(//button[text()='Login'])[1]").click()
    time.sleep(60)
    password_field = driver.find_element(By.ID, "password")
    assert password_field.is_displayed(), "Password field is not displayed"
    print("Password field is present on the login page.")
    driver.quit()









