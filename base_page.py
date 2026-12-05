class BasePage:
    def __init__(self, page):
        self.page = page

    def open(self, url):
        self.page.goto(url, wait_until="domcontentloaded")

    def click(self, locator):
        self.page.locator(locator).click()

    def fill(self, locator, value):
        self.page.locator(locator).fill(value)
