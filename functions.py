
import random
import pyautogui
import time


# ==========================================
# ISLAND CONFIGURATION
# ==========================================

islands = [
    'plant',
    'air',
    'bblizard',
    'bone',
    'celestial',
    'cold',
    'crystal',
    'earth',
    'ethereal',
    'etheral workshop',
    'faerie',
    'fire haven',
    'fire oasis',
    'light',
    'magical sanctum',
    'magical',
    'mech',
    'mirror air',
    'mirror cold',
    'mirror plant',
    'mythical',
    'paironormal major',
    'paironormal minor',
    'plasma',
    'psychic',
    'seasonal',
    'shadow',
    'shugabush',
    'water',
    'wublin'
]


class Bot:
    def __init__(self):
        self.running = True
        self.recent_action = "None"

        # Keep emergency failsafe enabled.
        pyautogui.FAILSAFE = True

    # ==========================================
    # CORE: IMAGE DETECTION
    # ==========================================

    def find_image(self, image, confidence=0.8):
        """Find an image. Return its coordinates or None."""

        try:
            location = pyautogui.locateCenterOnScreen(
                f"images/{image}.png",
                confidence=confidence
            )

            if location is None:
                print(f"[WARNING] {image} not found")
                return None

            return location

        except Exception as e:
            print(f"[ERROR] Image detection ({image}): {e}")
            return None

    # ==========================================
    # CORE: ACTION EXECUTION
    # ==========================================

    def click_image(self, image, confidence=0.8, delay=None):
        if not self.running:
            return False

        if delay is None:
            delay = random.uniform(0.8, 1.2)

        location = self.find_image(image, confidence)

        if location is None:
            return False

        try:
            pyautogui.click(location+(random.uniform(-25,25),random.uniform(-25,25)))
            self.recent_action = image
            time.sleep(delay)
            print(f"[SUCCESS] Clicked {image}")

            return True

        except Exception as e:
            print(f"[ERROR] Clicking {image}: {e}")
            return False

    # ==========================================
    # HIGH-LEVEL WORKFLOWS
    # ==========================================

    def collect(self):
        return self.pig() and self.gem()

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
    # ISLAND NAVIGATION  (So compliated I put it ona separate box)
    # ==========================================

    def switch_island(self, island):
        #ALLIGNMENT
        if not self.running:
            return False

        # Initial alignment
        self.map()
        
        time.sleep(1)
        
        self.main(confidence = 0.9)

        pyautogui.moveTo(500, 500)

        while not self.find_image("plant"):
            if not self.running:
                return False

            if self.click_image(island, confidence = 0.75):
                return self.click_image("go")
            
            pyautogui.scroll(100)

        # Search normal island menu
        for i in range(23):

            if not self.running:
                return False

            if self.click_image(island, confidence = 0.75):
                return self.click_image("go")

            pyautogui.scroll(-100)
            time.sleep(random.uniform(0.2, 0.4))

        # Normal menu unsuccessful: try mirror menu
        if not self.mirror():
            return False

        pyautogui.moveTo(500, 500)

        while not self.find_image("mirror plant"):
            if not self.running:
                return False

            if self.click_image(island, confidence = 0.75):
                return self.click_image("go")

            pyautogui.scroll(100)

        for i in range(10):
            if not self.running:
                return False

            if self.click_image(island, confidence = 0.75):
                return self.click_image("go")

            pyautogui.scroll(-100)
            time.sleep(random.uniform(0.2, 0.4))

        print(f"[FAILED] Could not find island: {island}")
        return False

    # ==========================================
    # LOWER-LEVEL COMPONENTS
    # ==========================================

    def pig(self):
        if self.click_image("pig", delay=1):
            return self.tick()

        return False

    def gem(self, confidence=0.8):
        return self.click_image("gem", confidence=confidence)

    def heart(self, confidence=0.8):
        return self.click_image("heart", confidence=confidence, delay=1)

    def clock(self, confidence=0.8):
        return self.click_image("clock", confidence=confidence, delay=1)

    def hatch(self, confidence=0.8):
        return self.click_image("hatch", confidence=confidence, delay=1)

    def tick(self, confidence=0.8):
        return self.click_image("tick", confidence=confidence, delay=1)

    def place(self, confidence=0.8):
        return self.click_image("place", confidence=confidence, delay=1)

    def breeding_structure(self, confidence=0.8):
        return self.click_image("breeding_structure", confidence=confidence, delay=1)

    def retry(self, confidence=0.8):
        return self.click_image("retry", confidence=confidence, delay=1)

    def main(self, confidence=0.8):
        return self.click_image("main", confidence=confidence, delay=1)

    def mirror(self, confidence=0.8):
        return self.click_image("mirror", confidence=confidence, delay=1)

    def map(self, confidence=0.8):
        return self.click_image("map", confidence=confidence, delay = 3)

    def x(self, confidence=0.8):
        return self.click_image("x", confidence=confidence, delay = 1)

    def zoom_out_fully(self):
        pyautogui.keyDown('ctrl')
        for i in range(10):
            pyautogui.scroll(-100)

        pyautogui.keyUp('ctrl')
    # ==========================================
    # ISLAND ROTATION
    # ==========================================

    def run(self):
        completed = 0
        failed = 0

        try:
            for index, island in enumerate(islands):

                if not self.running:
                    break

                print(
                    f"\n[ISLAND] {index + 1}/{len(islands)}: "
                    f"{island}"
                )

                # Navigate to island
                if not self.switch_island(island):
                    print(f"[WARNING] Skipping island: {island}")
                    failed += 1
                    continue

                time.sleep(5)

                self.x(confidence = 0.8)

                # Collect resources only
                if not self.collect():
                    print(f"[WARNING] Collection failed: {island}. Will not count towards failure")
                    continue

                completed += 1
                print(f"[SUCCESS] Finished island: {island}")

            print("\n========== ROTATION COMPLETE ==========")
            print(f"Completed: {completed}")
            print(f"Failed: {failed}")
            print(f"Total: {len(islands)}")

            return failed == 0

        except pyautogui.FailSafeException:
            print("[EMERGENCY] PyAutoGUI failsafe activated")
            return False

        except Exception as e:
            print(f"[FATAL ERROR] {e}")
            return False

        finally:
            self.end()
            self.status()

    # ==========================================
    # DEBUGGING / CONTROL
    # ==========================================

    def status(self):
        print(f"Running: {self.running}")
        print(f"Recent action: {self.recent_action}")

    def end(self):
        self.running = False
        self.recent_action = "end"
        print("[STOPPED] Program ended")


# ==========================================
# MAIN EXECUTION
# ==========================================

if __name__ == "__main__":
    bot = Bot()
    bot.run()
