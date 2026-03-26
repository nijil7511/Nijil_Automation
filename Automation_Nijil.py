import allure
import pytest
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


@pytest.fixture
def driver():
    options = Options()
    options.add_experimental_option("detach", True)
    driver = webdriver.Chrome(options=options)
    driver.maximize_window()
    yield driver
    driver.quit()

@allure.title("Verify user can successfully register")
@allure.description("Test to validate dropdown selection functionality")
@allure.severity(allure.severity_level.CRITICAL)

def test_enter_details(driver):
    with allure.step("Open Requested URL"):
        driver.get("https://demo.automationtesting.in/Register.html")
    with allure.step("Enter First Name"):
        driver.find_element(By.XPATH, ".//input[contains(@placeholder,'First Name')]").send_keys("Nijil")
    with allure.step("Enter Last Name"):
        driver.find_element(By.XPATH, ".//input[contains(@placeholder,'Last Name')]").send_keys("Venugopal")
    with allure.step("Enter Address"):
        driver.find_element(By.XPATH, ".//textarea[contains(@ng-model,'Adress')]").send_keys("Neetha House\nNadakkuthazhe PO\nVadakara")
    with allure.step("Enter Email"):
        driver.find_element(By.XPATH, ".//input[contains(@type,'email')]").send_keys("nijil.mv@gmail.com")
    with allure.step("Enter Phone Number"):
        driver.find_element(By.XPATH, ".//input[contains(@type,'tel')]").send_keys("7559833073")
    with allure.step("Select Gender"):
        driver.find_element(By.XPATH, ".//input[@value='FeMale']").click()
    with allure.step("Select Hobbies"):
        driver.find_element(By.XPATH,".//input[contains(@value,'Movies')]").click()
    with allure.step("Select Language"):
        driver.find_element(By.XPATH,".//div[contains(@id,'msdd')]").click()
        wait = WebDriverWait(driver, 10)
        driver.find_element(By.XPATH, ".//a[contains(text(),'English')]").click()
    with allure.step("Select Skill"):
        skills=driver.find_element(By.XPATH, ".//select[contains(@id,'Skills')]")
        sel_skill=Select(skills)
        sel_skill.select_by_visible_text("Android")
    with allure.step("Select Country"):
        country = driver.find_element(By.XPATH, ".//select[contains(@id,'countries')]")
        sel_skill = Select(country)
        sel_skill.select_by_visible_text("Select Country")
    with allure.step("Select Language"):
        driver.find_element(By.XPATH, ".//span[contains(@role,'combobox')]").click()
        wait = WebDriverWait(driver, 10)
        driver.find_element(By.XPATH, ".//li[contains(.,'India')]").click()
    with allure.step("Select DOB"):
        sel_year = driver.find_element(By.XPATH, ".//select[contains(@id,'yearbox')]")
        selected_year = Select(sel_year)
        selected_year.select_by_visible_text("1994")
        time.sleep(3)
        sel_month = driver.find_element(By.XPATH, ".//select[contains(@placeholder,'Month')]")
        selected_month = Select(sel_month)
        selected_month.select_by_visible_text("November")
        time.sleep(3)
        sel_day = driver.find_element(By.XPATH, ".//select[contains(@placeholder,'Day')]")
        selected_day = Select(sel_day)
        selected_day.select_by_visible_text("11")
    with allure.step("Enter Password"):
        driver.find_element(By.XPATH, ".//input[contains(@id,'firstpassword')]").send_keys("nijil@7511")
        driver.find_element(By.XPATH, ".//input[contains(@id,'secondpassword')]").send_keys("nijil@7511")
    with allure.step("Click Submit"):
        driver.find_element(By.XPATH, ".//button[contains(@id,'submitbtn')]").click()
        time.sleep(5)
    with allure.step("Click Switch To Tab"):
        driver.find_element(By.XPATH, ".//a[contains(.,'SwitchTo')]").click()
        wait = WebDriverWait(driver, 10)
    with allure.step("Click Alert"):
        wait.until(EC.element_to_be_clickable((By.XPATH, ".//a[contains(text(),'Alerts')]"))).click()
        time.sleep(3)
    with allure.step("Accept Alert"):
        driver.find_element(By.XPATH, ".//button[contains(text(),'click the button to display an  alert box:')]").click()
        time.sleep(3)
        driver.switch_to.alert.accept()
        time.sleep(3)
    with allure.step("Dismiss Alert"):
        driver.find_element(By.XPATH, ".//a[contains(.,'Alert with OK & Cancel')]").click()
        time.sleep(3)
        driver.find_element(By.XPATH, ".//button[contains(text(),'click the button to display a confirm box')]").click()
        driver.switch_to.alert.dismiss()
        time.sleep(3)
    with allure.step("Input Alert"):
        driver.find_element(By.XPATH, ".//a[contains(text(),'Alert with Textbox')]").click()
        time.sleep(3)
        driver.find_element(By.XPATH, ".//button[contains(text(),'click the button to demonstrate the prompt box')]").click()
        time.sleep(5)
        alert = driver.switch_to.alert
        time.sleep(3)
        alert.send_keys("Nijil")
        alert.accept()

        time.sleep(6)
        driver.quit()

