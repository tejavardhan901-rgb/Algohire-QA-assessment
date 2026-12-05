from automation.pages.base_page import BasePage

class HomePage(BasePage):
    URL = "https://automationintesting.online/"

    def open_home(self):
        self.open(self.URL)
