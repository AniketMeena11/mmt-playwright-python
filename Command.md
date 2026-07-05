### Running Tests (CLI Commands)

**Run all tests (default -> headless mode):**
`pytest test_playwright.py -s -v`

**Run tests in headed mode:**
`pytest test_playwright.py -s -v --headed`

**Run tests on different browsers:**
`pytest test_playwright.py -s -v --headed --browser firefox`
`pytest test_playwright.py -s -v --headed --browser chromium`

**Run a specific test:**
`pytest test_playwright.py::test_verify_page_title -s -v`


### Running Tests in Parallel
(Requires pytest-xdist)

`pytest test_playwright.py -s -v --headed --browser chromium -n=2`
`pytest test_playwright.py -s -v --headed --browser chromium -n 2`
`pytest test_playwright.py -s -v --headed --browser chromium --numprocesses=2`
`pytest test_playwright.py -s -v --headed --browser chromium --numprocesses 2`


