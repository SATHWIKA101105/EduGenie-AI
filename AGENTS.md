# AGENTS.md

This file provides guidance to agents when working with code in this repository.

## Documentation Context (Non-Obvious Only)

### No external docs exist — module docstrings are the only reference
There is no README, no wiki, no API docs. The only documentation is inline comments and a few docstrings. The comments in stub modules (e.g. `"This module will later be connected to IBM Bob"`) are the primary design intent signal.

### "AI" in feature names is aspirational, not implemented
All UI sections labeled "AI Lesson Plan Generator", "AI Quiz Generator", "AI Teaching Resource Generator" produce static template strings. The only modules with real logic are `analytics.py` (pandas) and `personalization.py` (rule-based thresholds).

### The Teacher Dashboard appears twice in app.py
A static placeholder dashboard at lines ~52–68 (hardcoded metrics: 40 students, 78%, 6 at-risk, 12 lessons) and a data-driven dashboard at lines ~1113–1270 that reads from `st.session_state.analysis`. They are separate UI sections — the top one is always visible, the bottom one only activates after CSV upload.

### `data/students.csv` is the only sample data
Six students: Aarav, Priya, Rahul, Ananya, Kiran, Sneha. Scores in Python, DBMS, Java, Networks. Rahul is the most at-risk (avg ~45). Use this file to verify analytics/intervention behavior without needing real data.
