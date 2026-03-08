# Agent Skill: Task Analyzer

Instructions:
1. Read a task file from Needs_Action/ or Inbox/.
2. Analyze the task for:
   - Priority (urgent, normal, low)
   - Category (email, payment, research, writing, etc.)
   - Required actions (read, write, search, calculate)
   - Dependencies (needs approval, needs external data)
3. Output a structured analysis:
   ```
   Task: [name]
   Priority: [level]
   Category: [type]
   Actions Needed: [list]
   Approval Required: [yes/no]
   ```
4. Based on analysis, decide which other skills to invoke.
5. If task is unclear, flag it for human review in Needs_Action/.
