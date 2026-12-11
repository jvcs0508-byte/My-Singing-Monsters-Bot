
import pyautogui
import time


class Bot:
    def __init__(self):
        self.running = True
        self.recent_action = "None"

    # ==========================================
    # CORE IMAGE DETECTION
    # ==========================================

    def find_image(self, image, confidence=0.8):
        """Find an image on screen. Return its centre or None."""

        try:
            location = pyautogui.locateCenterOnScreen(
                f"images/{image}.png",
                confidence=confidence
            )

            if location is None:
                print(f"[WARNING] {image}.png not found")
                return None

            return location

        except Exception as e:
            print(f"[ERROR] Finding {image}: {e}")
            return None

    def click_image(self, image, confidence=0.8, delay=1):
        """Find and click an image safely."""

        location = self.find_image(image, confidence)

        if location is None:
            return False

        pyautogui.click(location)
        self.recent_action = image
        time.sleep(delay)

        return True

    # ==========================================
    # HIGH-LEVEL COMPONENTS
    # ==========================================
    def collect(self):
        self.pig()
        self.gem()
        self.recent_action = "collect"

    def incubate(self):
        self.heart()
        self.clock()
        self.recent_action = "incubate"

    def symphonize(self):
        self.hatch()
        self.place()
        self.tick()
        self.zoom_out_fully()
        self.recent_action = "symphonize"

    def breed(self):
        self.breeding_structure()
        self.heart()
        self.retry()
        self.heart()
        self.clock()

    # ==========================================
    # LOWER-LEVEL COMPONENTS
    # ==========================================

    def pig(self):
        if self.click_image("pig", delay=1):
            self.click_image("tick", delay=3)

    def gem(self):
        self.click_image("gem", confidence=0.7)

    def heart(self):
        self.click_image("heart", delay=1)

    def clock(self):
        self.click_image("clock", delay=1)

    def hatch(self):
        self.click_image("hatch", delay=1)

    def tick(self):
        self.click_image("tick", delay=1)

    def place(self):
        self.click_image("place", delay=1)

    def breeding_structure(self):
        self.click_image("breeding_structure", delay=1)

    def retry(self):
        self.click_image("retry", delay=1)

    def zoom_out_fully(self):
        pyautogui.keyDown("ctrl")
        for i in range(10):
            pyautogui.scroll(-100)
        pyautogui.keyUp("ctrl")
    # ==========================================
    # DEBUGGING / CONTROL
    # ==========================================

    def status(self):
        print(f"Running: {self.running}")
        print(f"Recent action: {self.recent_action}")

    def end(self):
        self.running = False
        self.recent_action = "end"
        print("Program ended")


# ==========================================
# MAIN EXECUTION
# ==========================================

if __name__ == "__main__":
    bot = Bot()
    bot.pig()
    bot.gem()

    for i in range(2):
        bot.symphonize()

    for i in range(2):
        bot.incubate()

    for i in range(2):
        bot.breed()
