from playwright.sync_api import sync_playwright

def verify_game():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # 1. Navigate to the game
        page.goto("http://localhost:3000")

        # 2. Check for canvas
        canvas = page.locator("#gameCanvas")
        if canvas.is_visible():
            print("Canvas is visible")
        else:
            print("Canvas NOT visible")

        # 3. Take screenshot of initial state
        page.screenshot(path="tests/initial_state_py.png")
        print("Screenshot saved to tests/initial_state_py.png")

        # 4. Start game
        page.click("#gameCanvas")
        page.wait_for_timeout(1000)

        # 5. Take screenshot of playing state
        page.screenshot(path="tests/playing_state_py.png")
        print("Screenshot saved to tests/playing_state_py.png")

        browser.close()

if __name__ == "__main__":
    verify_game()
