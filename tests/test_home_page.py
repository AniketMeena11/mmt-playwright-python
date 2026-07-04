from pages.home_page import HomePage

def test_open_makemytrip(page):
    home = HomePage(page)
    home.open_application()