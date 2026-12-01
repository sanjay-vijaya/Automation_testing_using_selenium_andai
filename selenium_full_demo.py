"""
Selenium WebDriver - Full Demo (all keywords in one structured script)
Target site : https://coretechservice.vercel.app/
Run         : python selenium_full_demo.py
Needs       : pip install selenium   (Selenium 4.6+ => driver auto-download)

Note: Dropdown / checkbox / iframe / drag-drop elements may not exist on the real
site, so inject_demo_elements() adds a small demo panel to the page. That way
every keyword can be practised on any website.
"""

import os
import time

from selenium import webdriver
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

# ------------------------------------------------------------------ CONFIG
BASE_URL = "https://coretechservice.vercel.app/"
OTHER_URL = "https://example.com/"
SHOT_DIR = "screenshots"

DEMO_JS = """
var box = document.createElement('div');
box.id = 'demo-box';
box.style.cssText = 'position:fixed;top:10px;right:10px;z-index:99999;background:#fff;' +
  'color:#000;padding:12px;border:2px solid #333;width:270px;font:14px Arial;';
box.innerHTML = `
  <input id="username" name="user" class="demo-input" type="text" placeholder="username">
  <br><br>
  <select id="country">
    <option value="IN">India</option><option value="US">USA</option><option value="UK">UK</option>
  </select>
  <br><br>
  <select id="skills" multiple>
    <option>Python</option><option>Java</option><option>Selenium</option>
  </select>
  <br><label><input type="checkbox" id="agree"> Agree</label><br><br>
  <button id="submit" onclick="this.innerText='Submitted'">Submit</button>
  <br><br>
  <div id="drag" draggable="true"
       style="display:inline-block;width:60px;height:30px;background:#9cf;">Drag</div>
  <div id="drop"
       style="display:inline-block;width:60px;height:30px;background:#fc9;">Drop</div>
  <br><br>
  <iframe id="demo-frame" width="240" height="50"
    srcdoc="<button id='inside'>Inside Frame</button>"></iframe>
`;
document.body.appendChild(box);
"""


# ------------------------------------------------------------------ HELPERS
def step(title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)


def inject_demo_elements(driver):
    driver.execute_script(DEMO_JS)           # execute_script() -> run JavaScript


def first_link_text(driver):
    for a in driver.find_elements(By.TAG_NAME, "a"):
        if a.text.strip():
            return a.text.strip()
    return None


# ------------------------------------------------------------------ 1. BROWSER
def start_browser():
    step("1. WebDriver & Browser Functions")
    driver = webdriver.Chrome()              # Chrome browser start
    # driver = webdriver.Firefox()           # Firefox browser start
    # driver = webdriver.Edge()              # Edge browser start
    driver.maximize_window()                 # window maximize
    driver.get(BASE_URL)                     # website open
    print("Opened:", driver.current_url)
    return driver


# ------------------------------------------------------------------ 2. NAVIGATION
def navigation_demo(driver):
    step("2. Browser Navigation")
    print("Title       :", driver.title)             # property (no brackets)
    print("Current URL :", driver.current_url)       # property (no brackets)

    driver.get(OTHER_URL)
    print("Now at      :", driver.title)
    driver.back()                                    # previous page
    print("After back  :", driver.current_url)
    driver.forward()                                 # next page
    print("After fwd   :", driver.current_url)
    driver.refresh()                                 # page refresh
    driver.get(BASE_URL)                             # come back to our site
    inject_demo_elements(driver)                     # add demo form again after reload


# ------------------------------------------------------------------ 3. LOCATORS
def locators_demo(driver):
    step("3. Locators (find_element / find_elements / By.*)")
    driver.implicitly_wait(5)                        # global implicit wait

    print("ID           :", driver.find_element(By.ID, "username").tag_name)
    print("NAME         :", driver.find_element(By.NAME, "user").tag_name)
    print("CLASS_NAME   :", driver.find_element(By.CLASS_NAME, "demo-input").tag_name)
    print("TAG_NAME     :", driver.find_element(By.TAG_NAME, "body").tag_name)
    print("XPATH        :", driver.find_element(By.XPATH, "//input[@id='username']").tag_name)
    print("CSS_SELECTOR :", driver.find_element(By.CSS_SELECTOR, "input#username").tag_name)

    links = driver.find_elements(By.TAG_NAME, "a")   # list of elements
    print("Total links  :", len(links))

    text = first_link_text(driver)
    if text:
        print("LINK_TEXT         :", driver.find_element(By.LINK_TEXT, text).text)
        part = text.split()[0]
        print("PARTIAL_LINK_TEXT :", driver.find_element(By.PARTIAL_LINK_TEXT, part).text)

    # find_elements returns empty list (no exception) when nothing found
    print("Missing elements :", len(driver.find_elements(By.ID, "not_exist")))

    # find_element raises NoSuchElementException when nothing found
    try:
        driver.find_element(By.ID, "not_exist")
    except NoSuchElementException:
        print("NoSuchElementException handled")

    driver.implicitly_wait(0)                        # reset before using explicit waits


# ------------------------------------------------------------------ 4. WEBELEMENT
def webelement_demo(driver):
    step("4. WebElement Functions")
    username = driver.find_element(By.ID, "username")

    username.send_keys("Sanjay")                     # type text
    print("Value        :", username.get_attribute("value"))
    print("is_displayed :", username.is_displayed())
    print("is_enabled   :", username.is_enabled())
    username.clear()                                 # clear input
    username.click()                                 # click

    checkbox = driver.find_element(By.ID, "agree")
    print("Selected before :", checkbox.is_selected())
    checkbox.click()
    print("Selected after  :", checkbox.is_selected())

    button = driver.find_element(By.ID, "submit")
    print("Button text  :", button.text)             # text property


# ------------------------------------------------------------------ 5. WAITS
def waits_demo(driver):
    step("5. Wait Functions")
    wait = WebDriverWait(driver, 10)                 # explicit wait

    wait.until(EC.presence_of_element_located((By.ID, "username")))
    print("presence_of_element_located OK")

    wait.until(EC.visibility_of_element_located((By.ID, "username")))
    print("visibility_of_element_located OK")

    btn = wait.until(EC.element_to_be_clickable((By.ID, "submit")))
    btn.click()
    print("element_to_be_clickable OK ->", btn.text)

    try:
        WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.ID, "ghost")))
    except TimeoutException:
        print("TimeoutException handled (element never appeared)")

    time.sleep(1)                                    # fixed wait (avoid in real projects)


# ------------------------------------------------------------------ 6. DROPDOWN
def dropdown_demo(driver):
    step("6. Dropdown Functions")
    country = Select(driver.find_element(By.ID, "country"))

    country.select_by_value("US")
    print("By value :", country.first_selected_option.text)
    country.select_by_index(2)
    print("By index :", country.first_selected_option.text)
    country.select_by_visible_text("India")
    print("By text  :", country.first_selected_option.text)

    skills = Select(driver.find_element(By.ID, "skills"))   # multi-select
    skills.select_by_visible_text("Python")
    skills.select_by_visible_text("Selenium")
    print("Selected :", [o.text for o in skills.all_selected_options])
    skills.deselect_all()                            # only for multi-select
    print("After deselect_all :", len(skills.all_selected_options))


# ------------------------------------------------------------------ 7. ALERTS
def alert_demo(driver):
    step("7. Alert Functions")
    wait = WebDriverWait(driver, 10)

    # simple alert -> accept()
    driver.execute_script("setTimeout(function(){alert('Hello from Selenium');}, 300);")
    wait.until(EC.alert_is_present())
    alert = driver.switch_to.alert                   # alert access
    print("Alert text :", alert.text)
    alert.accept()                                   # OK

    # confirm alert -> dismiss()
    driver.execute_script("setTimeout(function(){confirm('Are you sure?');}, 300);")
    wait.until(EC.alert_is_present())
    driver.switch_to.alert.dismiss()                 # Cancel

    # prompt alert -> send_keys()
    driver.execute_script("setTimeout(function(){prompt('Your name?');}, 300);")
    wait.until(EC.alert_is_present())
    prompt = driver.switch_to.alert
    prompt.send_keys("Sanjay")                       # type in alert
    prompt.accept()


# ------------------------------------------------------------------ 8. FRAMES & WINDOWS
def frames_windows_demo(driver):
    step("8. Frames & Windows")

    # ---- Frames ----
    driver.switch_to.frame("demo-frame")             # by id/name
    inside = driver.find_element(By.ID, "inside")
    print("Inside frame :", inside.text)
    inside.click()
    driver.switch_to.parent_frame()                  # one level up
    driver.switch_to.frame(driver.find_element(By.TAG_NAME, "iframe"))  # by element
    driver.switch_to.default_content()               # back to main page

    # ---- Windows / Tabs ----
    main = driver.current_window_handle              # current window id
    print("Main window :", main)

    driver.switch_to.new_window("tab")               # new tab (Selenium 4)
    driver.get(OTHER_URL)
    print("All windows :", driver.window_handles)    # list of window ids
    print("New tab title :", driver.title)

    for handle in driver.window_handles:
        if handle != main:
            driver.switch_to.window(handle)          # switch window
            driver.close()                           # close only this tab

    driver.switch_to.window(main)                    # back to main tab
    print("Back on :", driver.title)


# ------------------------------------------------------------------ 9. MOUSE & KEYBOARD
def actions_demo(driver):
    step("9. Mouse & Keyboard Actions")
    actions = ActionChains(driver)

    box = driver.find_element(By.ID, "drag")
    drop = driver.find_element(By.ID, "drop")
    username = driver.find_element(By.ID, "username")

    link_text = first_link_text(driver)
    if link_text:
        link = driver.find_element(By.LINK_TEXT, link_text)
        actions.move_to_element(link).perform()      # hover
        print("Hover done")

    actions.double_click(box).perform()              # double click
    actions.context_click(box).perform()             # right click
    actions.send_keys(Keys.ESCAPE).perform()         # close context menu
    actions.drag_and_drop(box, drop).perform()       # drag and drop
    print("Double click, right click, drag-drop done")

    username.send_keys("selenium")
    username.click()
    # key_down / key_up -> Ctrl + A (select all text)
    ActionChains(driver).key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()
    username.send_keys(Keys.TAB)                     # Tab
    username.send_keys(Keys.ENTER)                   # Enter
    username.send_keys(Keys.ESCAPE)                  # Escape
    print("Keyboard keys done")


# ------------------------------------------------------------------ 10. SCREENSHOTS & COOKIES
def screenshot_cookie_demo(driver):
    step("10. Screenshots & Cookies")
    os.makedirs(SHOT_DIR, exist_ok=True)

    driver.save_screenshot(os.path.join(SHOT_DIR, "full_page.png"))
    driver.get_screenshot_as_file(os.path.join(SHOT_DIR, "full_page2.png"))
    driver.find_element(By.ID, "demo-box").screenshot(os.path.join(SHOT_DIR, "demo_box.png"))
    print("Screenshots saved in:", SHOT_DIR)

    driver.add_cookie({"name": "user", "value": "Sanjay"})
    driver.add_cookie({"name": "theme", "value": "dark"})
    print("All cookies :", [c["name"] for c in driver.get_cookies()])
    print("One cookie  :", driver.get_cookie("user"))

    driver.delete_cookie("user")                     # delete one
    print("After delete_cookie :", [c["name"] for c in driver.get_cookies()])
    driver.delete_all_cookies()                      # delete all
    print("After delete_all    :", len(driver.get_cookies()))


# ------------------------------------------------------------------ 11. JAVASCRIPT
def javascript_demo(driver):
    step("11. JavaScript (execute_script)")
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")  # scroll down
    time.sleep(1)
    driver.execute_script("window.scrollTo(0, 0);")                           # scroll up
    btn = driver.find_element(By.ID, "submit")
    driver.execute_script("arguments[0].click();", btn)                       # JS click
    print("JS click done ->", btn.text)


# ------------------------------------------------------------------ RUNNER
def safe_run(func, driver):
    """One failing step should not stop the remaining steps."""
    try:
        func(driver)
    except Exception as e:
        print(f"[FAILED] {func.__name__}: {type(e).__name__} - {e}")


def main():
    driver = start_browser()
    try:
        inject_demo_elements(driver)
        for func in (locators_demo, webelement_demo, waits_demo, dropdown_demo,
                     alert_demo, frames_windows_demo, actions_demo,
                     screenshot_cookie_demo, javascript_demo):
            safe_run(func, driver)
        safe_run(navigation_demo, driver)            # last, because it reloads the page
        print("\nAll steps finished.")
    finally:
        time.sleep(2)
        driver.quit()                                # close browser + all windows


if __name__ == "__main__":
    main()
