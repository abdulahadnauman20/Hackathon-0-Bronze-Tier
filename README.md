# AI Employee

An AI-powered employee assistant that helps manage tasks, track activities, and automate workflows.

## Folder Structure

- `Dashboard.md` - Main dashboard showing status and metrics
- `Company_Handbook.md` - Rules and guidelines for the AI employee
- `Needs_Action/` - Pending tasks requiring attention
- `Done/` - Completed tasks archive
- `Inbox/` - Incoming items for processing (watcher target)
- `Skills/` - Agent skill definitions (.md files)
- `Logs/` - Activity logs
- `Plan/` - Planning and strategy docs
- `filesystem_watcher.py` - File system watcher script

## Getting Started

### 1. Install Dependencies
```bash
pip install watchdog
```

### 2. Start the Watcher
```bash
python filesystem_watcher.py
```

### 3. Use the System
1. Drop any file into the `Inbox/` folder
2. Watcher automatically creates a task in `Needs_Action/`
3. AI processes tasks from `Needs_Action/`
4. Completed tasks move to `Done/`

## Agent Skills

| Skill | Purpose |
|-------|---------|
| SKILL_BasicLifeHandler | Core heartbeat, periodic checks |
| SKILL_TaskAnalyzer | Analyze & categorize tasks |
| SKILL_ReadFiles | Read file contents |
| SKILL_WriteFiles | Create/update files |
| SKILL_ProcessNeedsAction | Main processing workflow |
