import os
from datetime import datetime


class Screenshot:

    @staticmethod
    def capture(driver, test_name):

        screenshot_dir = "reports/screenshots"
        os.makedirs(screenshot_dir, exist_ok=True)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        file_path = os.path.join(
            screenshot_dir,
            f"{test_name}_{timestamp}.png"
        )

        driver.save_screenshot(file_path)

        return file_path