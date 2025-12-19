from playwright.sync_api import sync_playwright
from client import generate_reply
import time

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://web.whatsapp.com")
        page.wait_for_load_state("networkidle")

        print("📱 Scan QR Code")
        print("👉 OPEN A CHAT in WhatsApp Web")
        print("👉 CLICK BACK ON THIS TERMINAL")
        print("👉 THEN PRESS ENTER HERE")
        input()

        print("✅ Bot started. Watching for messages...")

        last_message = ""

        while True:
            try:
                print("👀 Loop running...")

                messages = page.locator(
                    "div.message-in span[dir='ltr']"
                )

                count = messages.count()
                print("📊 Incoming messages found:", count)

                if count == 0:
                    time.sleep(2)
                    continue

                last_msg = messages.nth(count - 1).inner_text().strip()
                print("🧾 Last incoming message:", last_msg)

                if last_msg == last_message:
                    print("⏩ Same message, skipping")
                    time.sleep(2)
                    continue

                last_message = last_msg

                reply = generate_reply("Friend", last_msg)
                print("🤖 Reply:", reply)

                input_box = page.locator(
                    "footer div[contenteditable='true']"
                )

                if input_box.count() == 0:
                    print("❌ Input box not found")
                    time.sleep(2)
                    continue

                input_box.click()
                input_box.fill(reply)
                input_box.press("Enter")

                print("✅ Reply sent")
                time.sleep(4)

            except Exception as e:
                print("❌ Error:", e)
                time.sleep(3)

if __name__ == "__main__":
    main()
