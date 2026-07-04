from playwright.sync_api import Page


class HomePage:
    def __init__(self,page:Page):
        self.page = page 

    def open_application(self):
        self.page.goto("https://www.makemytrip.com/")
