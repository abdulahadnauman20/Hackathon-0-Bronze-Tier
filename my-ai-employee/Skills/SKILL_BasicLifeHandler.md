# Agent Skill: Basic Life Handler

Instructions:
- This is the core "heartbeat" skill that runs periodically.
- Check all folders for new items (Inbox, Needs_Action).
- Log every action to Logs/activity_log.md with timestamp.
- If no tasks found, wait or check again after interval.
- Always maintain politeness and professionalism (per Company_Handbook.md).
- For payments > $100 or sensitive actions, pause and request human approval.
- Output status after each cycle: "Life cycle complete. Status: [idle/busy/waiting]"
