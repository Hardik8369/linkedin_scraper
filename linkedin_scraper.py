import undetected_chromedriver as uc
import time
import random
import csv
from selenium.webdriver.common.by import By

EMAIL = "hardik808369@gmail.com"
PASSWORD = "Hardi@808369"

def human_delay(min_sec=2, max_sec=5):
    time.sleep(random.uniform(min_sec, max_sec))

print("Starting browser...")
driver = uc.Chrome(version_main=149)
driver.get("https://www.linkedin.com/login")
time.sleep(15)

try:
    # Login
    inputs = driver.find_elements(By.TAG_NAME, "input")
    visible_inputs = [i for i in inputs if i.is_displayed()]
    email_box = visible_inputs[0]
    email_box.click()
    time.sleep(1)
    for letter in EMAIL:
        email_box.send_keys(letter)
        time.sleep(random.uniform(0.1, 0.3))
    human_delay(1, 2)
    pass_box = visible_inputs[1]
    pass_box.click()
    time.sleep(1)
    for letter in PASSWORD:
        pass_box.send_keys(letter)
        time.sleep(random.uniform(0.1, 0.3))
    human_delay(1, 2)
    buttons = driver.find_elements(By.TAG_NAME, "button")
    sign_in_buttons = [
        b for b in buttons if b.text.strip() == "Sign in"
    ]
    sign_in_buttons[-1].click()
    print("Logged in!")
    human_delay(5, 8)

    # Search posts
    search_url = "https://www.linkedin.com/search/results/content/?keywords=computer+networking+fresher&sortBy=relevance"
    driver.get(search_url)
    print("Waiting for posts...")
    time.sleep(15)

    # Scroll slowly like human
    for scroll in range(5):
        driver.execute_script(
            f"window.scrollTo(0, {300 * scroll});"
        )
        time.sleep(2)

    # Collect all spans
    all_spans = driver.find_elements(By.TAG_NAME, "span")

    # Separate content and numbers
    post_contents = []
    numbers = []

    for span in all_spans:
        try:
            text = span.text.strip()
            if not text:
                continue

            # Engagement numbers — short with digits
            if (len(text) < 10
                    and any(char.isdigit() for char in text)
                    and "•" not in text
                    and "₹" not in text
                    and "3rd" not in text):
                numbers.append(text)

            # Post content — long text
            elif len(text) > 80:
                post_contents.append(text[:150])

        except:
            pass

    print(f"Found {len(post_contents)} post contents")
    print(f"Found {len(numbers)} numbers")

    # Group numbers into likes/comments/reposts
    # They come in groups of 3
    engagement = []
    i = 0
    while i < len(numbers) - 2:
        try:
            likes = numbers[i]
            comments = numbers[i+1]
            reposts = numbers[i+2]
            engagement.append({
                "likes": likes,
                "comments": comments,
                "reposts": reposts
            })
            i += 3
        except:
            i += 1

    print(f"Found {len(engagement)} engagement groups")

    # Save to CSV
    with open("networking_data.csv", "w",
              newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "post_number",
            "content_preview",
            "likes",
            "comments",
            "reposts",
            "topic",
            "fresher_relevant"
        ])

        for i in range(max(len(post_contents),
                          len(engagement))):
            content = (post_contents[i]
                      if i < len(post_contents) else "")
            eng = (engagement[i]
                  if i < len(engagement)
                  else {"likes":"0",
                        "comments":"0",
                        "reposts":"0"})

            writer.writerow([
                i+1,
                content,
                eng["likes"],
                eng["comments"],
                eng["reposts"],
                "Computer Networking",
                "Yes"
            ])
            print(f"Post {i+1}: "
                  f"likes={eng['likes']} "
                  f"comments={eng['comments']}")

    print("\nSaved to final_linkedin_data.csv!")

except Exception as e:
    print("Error:", e)
    driver.save_screenshot("error.png")

print("Done!")
time.sleep(10)
driver.quit()