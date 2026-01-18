from dateutil import parser

# Example messages
messages = [
    "Assignment submit 25 January",
    "Test on 30 January",
    "Meeting tomorrow"
]

keywords = ["assignment", "test"]

for msg in messages:
    msg_lower = msg.lower()
    if any(word in msg_lower for word in keywords):
        try:
            date = parser.parse(msg, fuzzy=True)
            print(f"Detected: {msg} → {date}")
            # Demo / hackathon ready: just print instead of calendar
            print(f"Reminder set for: {msg} on {date}")
        except:
            print("Date not found in message:", msg)

print("All reminders processed ✅")
