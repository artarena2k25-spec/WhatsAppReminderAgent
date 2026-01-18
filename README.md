# WhatsApp Assignment & Test Reminder Agent

## Description
Python project that detects important WhatsApp messages about assignments or tests, parses their dates, and sets reminders. For hackathon demo, reminders are printed to the terminal.

---

## Features
- Detects messages with keywords: `assignment`, `test`
- Parses dates from messages (e.g., "25 January")
- Prints reminders in terminal
- Works on Ubuntu/Linux/Mac/Windows without Selenium crashes

---

## Files
- `main.py` → Core logic: message reading, date parsing, reminder printing
- `calendar_event.py` → Optional, for Google Calendar integration
- `credentials.json` → Optional, Google Cloud service account

---

## Instructions
1. Open terminal in project folder
2. Activate virtual environment:
   ```bash
   source venv/bin/activate
3. Run the script:
   ```bash
   python main.py
4. Terminal will display detected messages and reminders.

#sample output:
Detected: Assignment submit 25 January → 2026-01-25 00:00:00
Reminder set for: Assignment submit 25 January on 2026-01-25 00:00:00
Detected: Test on 30 January → 2026-01-30 00:00:00
Reminder set for: Test on 30 January on 2026-01-30 00:00:00
All reminders processed ✅

#Flow Diagram
WhatsApp Messages (simulated)
            |
            v
   Filter by Keywords
  (assignment/test only)
            |
            v
       Date Parsing
            |
            v
   Print Reminder / Calendar Event
# Notes section
## Notes
- Messages are simulated for demo and cross-platform stability.
- Google Calendar integration is optional.
