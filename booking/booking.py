from selenium import webdriver
from booking.constants import BASE_URL
from selenium.webdriver.common.by import By

class Booking(webdriver.Chrome):
    def __init__(self, teardown=False):
        super().__init__()
        self.teardown = teardown
        self.implicitly_wait(10)
        self.maximize_window()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if self.teardown:
            self.quit()

    def land_first_page(self):
        self.get(BASE_URL)
        close_element = self.find_element(
            By.CSS_SELECTOR,
            'button[aria-label="סגירת חלונית המידע בנושא התחברות לחשבון."]'
        )
        close_element.click()

    def change_language(self, language):
        language_element = self.find_element(
            By.CSS_SELECTOR,
            'button[data-testid="header-language-picker-trigger"]'
        )
        language_element.click()
        lan_element = self.find_element(
            By.XPATH,
            f"//span[contains(@class,'Picker_selection-text') and text()='{language}']"
        )
        lan_element.click()

    def change_currency(self, currency_code):
        currency_element = self.find_element(
            By.CSS_SELECTOR,
            'button[data-testid="header-currency-picker-trigger"]'
        )
        currency_element.click()
        usd_element = self.find_element( By.XPATH, f"//button[.//div[text()='{currency_code}']]" )
        usd_element.click()

    def search_place(self, search_place):
        search_element = self.find_element(By.NAME, "ss")
        search_element.clear()
        search_element.send_keys(search_place)
        selected_place = self.find_element(By.XPATH, f"//div//div[text()='{search_place}']")
        selected_place.click()

    def select_check_in_date(self, duration, month, year):
        #date_box = self.find_element(By.CSS_SELECTOR, 'span[data-testid="searchbox-dates-container"]')
        #date_box.click()
        flexable_button = self.find_element(By.ID, "flexible-searchboxdatepicker-tab-trigger")
        flexable_button.click()
        duration_time = self.find_element(By.XPATH, f"//fieldset//div[contains(text(),'{duration}')]")
        duration_time.click()
        month_and_year = self.find_element(By.XPATH, f"//fieldset//span[contains(., '{month}') and contains(., '{year}')]")
        month_and_year.click()
        select_date_button = self.find_element(By.XPATH, f"//button[contains(., 'Select dates')]")
        select_date_button.click()

    def select_number_of_people(self, adults, children, rooms):
        occupancy_box = self.find_element(By.CSS_SELECTOR, 'button[data-testid="occupancy-config"]')
        occupancy_box.find_element(By.CSS_SELECTOR, 'span[data-testid="searchbox-form-button-icon"]').click()
        adults_input = self.find_element(By.XPATH, "//div[label[@for='group_adults']]//input")

        adults_input.find_element(By.CSS_SELECTOR, 'button[tabindex="-1"]').click()
        children_input = self.find_element(By.XPATH, "//div[label[@for='group_children']]//input")

        rooms_input = self.find_element(By.CSS_SELECTOR, "//div[label[@for='no_rooms']]//input")

    def submit(self):
        submit_button = self.find_element(By.CSS_SELECTOR, 'button[type="submit"]')
        submit_button.click()

