import random
import time
import pyautogui


# ==========================================
# ISLAND CONFIGURATION
# ==========================================

ISLANDS = [
    'plant', 'air', 'bblizard', 'bone', 'celestial',
    'cold', 'crystal', 'earth', 'ethereal', 'Ethereal Workshop',
    'faerie', 'fire haven', 'fire oasis', 'light',
    'magical sanctum', 'magical', 'mech', 'mirror air',
    'mirror cold', 'mirror plant', 'mythical',
    'paironormal major', 'paironormal minor', 'plasma',
    'psychic', 'seasonal', 'shadow', 'shugabush',
    'water', 'wublin'
]


class Bot:
    """Automates island navigation and reward collection."""

    def __init__(self):
        self.running = True
        self.recent_action = "None"

        # Move the mouse to a screen corner to stop the bot.
        pyautogui.FAILSAFE = True

    # ==========================================
    # IMAGE DETECTION
    # ==========================================

    def find_image(self, image, confidence=0.8):
        """
        Search the screen for an image.

        Returns its centre coordinates if found,
        or None if detection fails.
        """
        try:
            return pyautogui.locateCenterOnScreen(
                f"images/{image}.png",
                confidence=confidence
            )

        except Exception as error:
            print(f"[ERROR] Detection failed for '{image}': {error}")
            return None

    # ==========================================
    # ACTION EXECUTION
    # ==========================================

    def click_image(
        self,
        image,
        confidence=0.8,
        offset=(random.uniform(-25, 25), random.uniform(-25, 25)),
        delay=None
    ):
        """
        Find an image, click at an offset from its centre,
        and wait before continuing.

        Returns True if the click succeeds.
        """
        if not self.running:
            return False

        if delay is None:
            delay = random.uniform(0.8, 1.2)

        location = self.find_image(image, confidence)

        if location is None:
            return False

        try:
            pyautogui.click(location + offset)

            self.recent_action = image
            time.sleep(delay)

            print(f"[ACTION] Clicked '{image}'")
            return True

        except Exception as error:
            print(f"[ERROR] Failed to click '{image}': {error}")
            return False

    # ==========================================
    # WORKFLOWS
    # ==========================================

    def collect(self):
        """Collect the island's available rewards."""
        self.pig()
        time.sleep(5)

        return self.gem()

    def incubate(self):
        """Handle the incubation workflow."""
        self.heart()
        self.clock()

        self.recent_action = "incubate"

    def symphonize(self):
        """Handle the monster hatching and placement workflow."""
        self.hatch()
        self.place()
        self.tick()
        self.zoom_out_fully()

        self.recent_action = "symphonize"

    def breed(self):
        """Handle the breeding workflow."""
        self.breeding_structure()
        self.heart()
        self.retry()
        self.heart()
        self.clock()

    # ==========================================
    # ISLAND NAVIGATION
    # ==========================================

    def align_menu(self, anchor, island):
        """
        Scroll the island menu until its top anchor is visible.

        If the requested island is found during alignment,
        select it immediately instead.
        """
        attempts = 0
        max_attempts = 40

        print(f"[NAVIGATION] Aligning menu using '{anchor}'")

        while not self.find_image(anchor):
            if not self.running:
                return False, False

            if attempts >= max_attempts:
                print(
                    f"[ERROR] Could not align menu "
                    f"after {max_attempts} attempts"
                )
                return False, False

            # Check whether the target island is already visible.
            if self.click_image(
                island,
                confidence=0.75,
                offset=(
                    600 + random.randint(-25, 25),
                    random.randint(-25, 25)
                ),
                delay=1
            ):
                print(f"[NAVIGATION] Found '{island}' during alignment")
                return False, self.click_image("go")

            pyautogui.scroll(100)
            attempts += 1

        print("[NAVIGATION] Menu aligned")
        return True, False

    def search_menu(self, island, attempts):
        """
        Search for an island by repeatedly scrolling through the menu.

        Returns the result of selecting the island,
        or None if the island cannot be found.
        """
        print(
            f"[NAVIGATION] Searching for '{island}' "
            f"({attempts} attempts)"
        )

        for attempt in range(1, attempts + 1):
            if not self.running:
                return False

            if self.click_image(
                island,
                confidence=0.75,
                offset=(
                    random.randint(-25, 25) + 600,
                    random.randint(-25, 25) + 100
                ),
                delay=1
            ):
                print(
                    f"[NAVIGATION] Found '{island}' "
                    f"on attempt {attempt}"
                )
                return self.click_image("go")

            pyautogui.scroll(-100)
            time.sleep(random.uniform(0.2, 0.4))

        print(
            f"[NAVIGATION] '{island}' "
            f"not found after {attempts} attempts"
        )
        return None

    def switch_island(self, island):
        """
        Navigate to the requested island.

        Searches normal islands first, then switches to
        the mirror island menu if necessary.
        """
        if not self.running:
            return False

        print("[NAVIGATION] Opening island map")

        if not self.map():
            print("[ERROR] Could not open island map")
            return False

        if not self.main(confidence=0.9):
            print("[ERROR] Could not open island selection menu")
            return False

        pyautogui.moveTo(500, 500)

        # Search the normal island menu.
        print("[NAVIGATION] Searching normal islands")

        aligned, result = self.align_menu("plant", island)

        if not aligned:
            return result

        result = self.search_menu(island, 23)

        if result is not None:
            return result

        # Search the mirror island menu.
        print("[NAVIGATION] Switching to mirror islands")

        if not self.mirror():
            print("[ERROR] Could not open mirror islands")
            return False

        pyautogui.moveTo(500, 500)

        aligned, result = self.align_menu("mirror plant", island)

        if not aligned:
            return result

        result = self.search_menu(island, 10)

        if result is not None:
            return result

        print(f"[ERROR] Island '{island}' could not be located")
        return False

    # ==========================================
    # LOWER-LEVEL COMPONENTS
    # ==========================================

    def pig(self, confidence=0.9, delay=1):
        """Click the reward pig and confirm the collection."""
        if self.click_image(
            "pig",
            confidence,
            delay=random.uniform(delay, delay + 0.5)
        ):
            return self.tick()

        return False

    def gem(self, confidence=0.7, delay=1):
        """Collect the available gem."""
        return self.click_image(
            "gem",
            confidence,
            delay=random.uniform(delay, delay + 0.5)
        )

    def heart(self, confidence=0.8, delay=1):
        """Click the heart interaction."""
        return self.click_image(
            "heart",
            confidence,
            delay=random.uniform(delay, delay + 0.5)
        )

    def clock(self, confidence=0.8, delay=1):
        """Click the clock interaction."""
        return self.click_image(
            "clock",
            confidence,
            delay=random.uniform(delay, delay + 0.5)
        )

    def hatch(self, confidence=0.8, delay=1):
        """Click the hatch button."""
        return self.click_image(
            "hatch",
            confidence,
            delay=random.uniform(delay, delay + 0.5)
        )

    def tick(self, confidence=0.8, delay=1):
        """Confirm an interaction using the tick button."""
        return self.click_image(
            "tick",
            confidence,
            delay=random.uniform(delay, delay + 0.5)
        )

    def place(self, confidence=0.8, delay=1):
        """Click the monster placement button."""
        return self.click_image(
            "place",
            confidence,
            delay=random.uniform(delay, delay + 0.5)
        )

    def breeding_structure(self, confidence=0.8, delay=1):
        """Open the breeding structure."""
        return self.click_image(
            "breeding_structure",
            confidence,
            delay=random.uniform(delay, delay + 0.5)
        )

    def retry(self, confidence=0.8, delay=1):
        """Click the retry button."""
        return self.click_image(
            "retry",
            confidence,
            delay=random.uniform(delay, delay + 0.5)
        )

    def main(self, confidence=0.8, delay=1):
        """Open the main island selection menu."""
        return self.click_image(
            "main",
            confidence,
            delay=random.uniform(delay, delay + 0.5)
        )

    def mirror(self, confidence=0.8, delay=1):
        """Open the mirror island selection menu."""
        return self.click_image(
            "mirror",
            confidence,
            delay=random.uniform(delay, delay + 0.5)
        )

    def map(self, confidence=0.8, delay=3):
        """Open the island map."""
        return self.click_image(
            "map",
            confidence,
            delay=random.uniform(delay, delay + 0.5)
        )

    def x(self, confidence=0.8, delay=1):
        """Close the current interface."""
        return self.click_image(
            "x",
            confidence,
            delay=random.uniform(delay, delay + 0.5)
        )

    def zoom_out_fully(self):
        """Zoom out repeatedly while ensuring Ctrl is released."""
        pyautogui.keyDown('ctrl')

        try:
            for _ in range(10):
                pyautogui.scroll(-100)

        finally:
            pyautogui.keyUp('ctrl')

    # ==========================================
    # ISLAND ROTATION
    # ==========================================

    def run(self):
        """
        Process every configured island.

        Tracks navigation failures separately from
        collection failures.
        """
        completed = 0
        failed = 0
        collection_failed = 0

        print(
            f"[START] Beginning rotation "
            f"of {len(ISLANDS)} islands"
        )

        try:
            for index, island in enumerate(ISLANDS):

                if not self.running:
                    break

                print(
                    f"\n========== ISLAND "
                    f"{index + 1}/{len(ISLANDS)}: "
                    f"{island.upper()} =========="
                )

                # Navigate to the requested island.
                if not self.switch_island(island):
                    print(f"[SKIP] Navigation failed: {island}")
                    failed += 1
                    continue

                # Collect the island's available rewards.
                print(
                    f"[COLLECTION] Preparing to collect "
                    f"on '{island}'"
                )

                time.sleep(5)
                self.x()
                self.zoom_out_fully()

                if not self.collect():
                    print(
                        f"[WARNING] Collection unsuccessful "
                        f"on '{island}'"
                    )
                    collection_failed += 1
                    continue

                completed += 1
                print(f"[SUCCESS] Completed '{island}'")

            # Display the final rotation statistics.
            print("\n========== ROTATION SUMMARY ==========")
            print(f"Successfully completed: {completed}")
            print(f"Navigation failures: {failed}")
            print(f"Collection failures: {collection_failed}")
            print(
                f"Islands processed: "
                f"{completed + failed + collection_failed}"
            )
            print(f"Islands configured: {len(ISLANDS)}")

            return failed == 0

        except pyautogui.FailSafeException:
            print("[EMERGENCY] PyAutoGUI failsafe activated")
            return False

        except Exception as error:
            print(
                f"[FATAL] Unexpected error: "
                f"{type(error).__name__}: {error}"
            )
            return False

        finally:
            self.end()
            self.status()

    # ==========================================
    # DEBUGGING / CONTROL
    # ==========================================

    def status(self):
        """Display the bot's final status."""
        print("\n========== BOT STATUS ==========")
        print(f"Running: {self.running}")
        print(f"Last action: {self.recent_action}")

    def end(self):
        """Stop the bot and update its status."""
        self.running = False
        self.recent_action = "end"

        print("\n[STOPPED] Bot execution ended")


# ==========================================
# MAIN EXECUTION
# ==========================================

if __name__ == "__main__":
    bot = Bot()
    bot.run()
