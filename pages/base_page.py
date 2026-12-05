from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from data.config import DEFAULT_TIMEOUT


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    def open_url(self, url):
        self.driver.get(url)

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def find_elements(self, locator):
        return self.driver.find_elements(*locator)

    def wait_for_visible(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    def wait_for_clickable(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )

    def wait_for_text(self, locator, text, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(locator, text)
        )

    def click(self, locator):
        self.wait_for_clickable(locator).click()

    def js_click(self, locator):
        element = self.wait_for_clickable(locator)
        self.driver.execute_script('arguments[0].click();', element)
        return element

    def js_click_element(self, element):
        self.driver.execute_script('arguments[0].click();', element)

    def wait_for_invisible(self, locator, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator)
        )

    def wait_until(self, condition, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(condition)

    def get_text(self, locator):
        return self.find_element(locator).text

    def refresh(self):
        self.driver.refresh()

    def drag_and_drop(self, source, target):
        self.driver.execute_script('arguments[0].scrollIntoView({block:"center"});', target)
        self.driver.execute_script('arguments[0].scrollIntoView({block:"center"});', source)
        script = (
            "function fire(el, type, x, y, dt){"
            "var evt=new DragEvent(type,{bubbles:true,cancelable:true,"
            "clientX:x||0,clientY:y||0,dataTransfer:dt});el.dispatchEvent(evt);}"
            "var src=arguments[0], dst=arguments[1];"
            "var dt=new DataTransfer();dt.effectAllowed='copyMove';dt.setData('text/plain','drag');"
            "var s=src.getBoundingClientRect(), t=dst.getBoundingClientRect();"
            "var sx=isFinite(s.left)?s.left+s.width/2:innerWidth/2;"
            "var sy=isFinite(s.top)?s.top+s.height/2:innerHeight/2;"
            "var tx=isFinite(t.left)?t.left+t.width/2:innerWidth/2;"
            "var ty=isFinite(t.top)?t.top+t.height/2:innerHeight/2;"
            "fire(src,'dragstart',sx,sy,dt);"
            "var at=document.elementFromPoint(tx,ty)||dst;"
            "var dropEl=at;"
            "while(dropEl && dropEl!==document.documentElement && !(dropEl.classList&&dropEl.classList.contains('BurgerConstructor'))){"
            "dropEl=dropEl.parentElement;}"
            "if(dropEl===document.documentElement||!dropEl){dropEl=dst;}"
            "fire(dropEl,'dragover',tx,ty,dt);"
            "fire(dropEl,'drop',tx,ty,dt);"
            "fire(src,'dragend',sx,sy,dt);"
        )
        self.driver.execute_script(script, source, target)