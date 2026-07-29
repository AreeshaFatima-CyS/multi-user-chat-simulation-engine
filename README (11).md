# Multi-User Chat Simulation Engine

A simple CLI-based chat system built in Python. It simulates multiple users talking to each other in real time using threading, and keeps a persistent log of every message.

## Features

- Add multiple users with unique usernames
- Simulate simultaneous chatting using threads (each user "types" on its own thread)
- Send messages manually — broadcast to everyone or DM a specific user
- Timestamps on every message
- Chat history saved to `chat_log.json` so it survives restarts
- Simple menu-driven interface, no setup required

## Requirements

- Python 3.7+
- No external libraries needed (uses only the standard library)

## How to Run

```bash
python chat_engine.py
```

You'll see a menu:

```
1. Add user
2. Start chat simulation
3. Send message
4. View chat history
5. Exit
```

## Usage

1. **Add users** first (option 1) — you need at least two before running a simulation.
2. **Start chat simulation** (option 2) to watch simulated users auto-chat with each other on separate threads.
3. **Send message** (option 3) to manually post a message as any added user, either to everyone or to one specific user.
4. **View chat history** (option 4) to see the last 20 messages.
5. **Exit** (option 5) to close the app. Your chat history is saved automatically.

## Chat Logs

All messages are stored in `chat_log.json` in the same folder as the script. Each entry includes the sender, recipient, message text, and timestamp.

## Notes

- Thread safety is handled with a lock around message writes, so simulated users can post at the same time without corrupting the log.
- This is a simulation/learning project, not a production chat server — there's no real networking involved, everything runs in one process.

## Possible Extensions

- GUI version using Tkinter
- Group chat rooms
- Online/offline user status
- Emoji support
