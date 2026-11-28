import threading, time, base64, urllib.parse, shutil
from playwright.sync_api import sync_playwright

wa_state = {"status": "Starting", "qr": "", "user": ""}
msg_queue = []

def _wa_worker():
    global wa_state
    while True:
        try:
            with sync_playwright() as p:
                try:
                    ctx = p.chromium.launch_persistent_context("./wa_profile", channel="chrome", headless=False, args=["--window-size=450,450", "--window-position=10,10"])
                except Exception:
                    ctx = p.chromium.launch_persistent_context("./wa_profile", headless=False, args=["--window-size=450,450", "--window-position=10,10"])
                page = ctx.pages.pop(0) if ctx.pages else ctx.new_page()
                page.goto("https://whatsapp.com", timeout=60000)
                while True:
                    if page.locator('#pane-side, div[aria-label="Chat list"]').count() > 0:
                        wa_state = {"status": "Connected", "qr": "", "user": "Linked"}
                        if msg_queue:
                            phone, text = msg_queue.pop(0)
                            page.goto(f"https://whatsapp.com/send?phone={phone}&text={text}")
                            btn = page.locator('button[aria-label="Send"], span[data-icon="send"]')
                            btn.wait_for(timeout=25000); time.sleep(1); btn.first.click(); time.sleep(2)
                    elif page.locator('canvas').count() > 0:
                        png = page.locator('canvas').first.screenshot()
                        wa_state = {"status": "QR_Ready", "qr": "data:image/png;base64," + base64.b64encode(png).decode(), "user": ""}
                    time.sleep(2)
        except Exception as e:
            wa_state = {"status": str(e)[:50], "qr": "", "user": ""}; time.sleep(3)

def start_wa_bridge(): threading.Thread(target=_wa_worker, daemon=True).start()
def queue_wa_message(phone, text): msg_queue.append((phone, urllib.parse.quote(text)))
def reset_wa_session():
    global wa_state; wa_state = {"status": "Restarting", "qr": "", "user": ""}
    shutil.rmtree("./wa_profile", ignore_errors=True)
