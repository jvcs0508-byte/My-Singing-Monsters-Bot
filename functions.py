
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
    'clubbox',
    'cold',
    'composer',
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
    'tribal',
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
            pyautogui.click(location)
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
        if not self.map():
            return False

        if not self.main():
            return False


        pyautogui.moveTo(500, 500)

        for i in range(25):
            if not self.running:
                return False

            if self.find_image("plant"):
                break

            pyautogui.scroll(100)

        # Search normal island menu
        for i in range(25):

            if not self.running:
                return False

            if self.click_image(island):
                return self.click_image("go")

            pyautogui.scroll(-100)
            time.sleep(random.uniform(0.2, 0.4))

        # Normal menu unsuccessful: try mirror menu
        if not self.mirror():
            return False

        for i in range(25):

            if not self.running:
                return False

            if self.click_image(island):
                return self.click_image("go")

            pyautogui.scroll(100)
            time.sleep(random.uniform(0.05, 0.15))

        print(f"[FAILED] Could not find island: {island}")
        return False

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

    def main(self):
        self.click_image("main", delay=1)

    def mirror(self):
        self.click_image("mirror", delay=1)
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

                # Collect resources only
                if not self.collect():
                    print(f"[WARNING] Collection failed: {island}")
                    failed += 1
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
