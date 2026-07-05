#playwright sync basic 

from playwright.sync_api import Page, expect 

def test_verifyPageUrl(page:Page):
    page.goto("https://www.google.com/")  # passing url 

    pageurl = page.url
    print("URL of this page ", pageurl)


    expect(page).to_have_url("https://www.google.com/") # expected url 


def test_verifyPageTitle(page:Page):
    page.goto("https://www.google.com/") 

    title = page.title
    print("Title of this Page ", title)
    expect(page).to_have_title("Google")