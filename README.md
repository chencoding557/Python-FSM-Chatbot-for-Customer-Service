# Python Finite State Machine (FSM) Chatbot 🤖

A lightweight, state-driven customer service chatbot built in Python using Object-Oriented Programming and a Finite State Machine (FSM) architecture.

Overview
`Chatbot_Mark_I` manages conversational flow by transitioning between defined states based on keyword detection in user input. The bot guides users from an initial greeting into dedicated handling states—such as placing orders, logging support tickets, directing general requests, or recording feedback—before cleanly terminating the session.

State Machine Architecture
The chatbot operates across seven distinct states:

 State | Description 
 **`INITIATION`** | Starting state; greets the user and transitions immediately to `Q and A`. 
 **`Q and A`** | Main routing hub; parses user input for keywords (`order`, `support`, `general request`, `feedback`, `goodbye`) and transitions accordingly. 
 **`ORDER`** | Captures the user's requested item, confirms the order, and transitions to `END`. 
 **`SUPPORT`** | Logs the user's reported issue for team follow-up and transitions to `END`. 
 **`G-REQUEST`** | Directs the user to the FAQ page and transitions to `END`. 
 **`USER-FEEDBACK`** | Records user feedback for future improvements and transitions to `END`. 
 **`END`** | Terminal state; concludes the interactive conversation loop. 

Key Features
* **Object-Oriented Design:** Encapsulates state tracking and transition logic inside the `Chatbot_Mark_I` class, including a custom `__str__` method for inspecting the active state.
* **Keyword-Based Routing:** Normalizes user input (`lower()`) to match conversational intents and handles unrecognized inputs gracefully without breaking state.
* **Interactive CLI Loop:** Includes a built-in `__main__` execution block for testing live multi-turn conversations directly in the terminal.

How to Run
1. Ensure you have **Python 3** installed on your machine.
2. Rename `Python FSM Chatbot.txt` to `chatbot.py` (if not already saved with a `.py` extension).
3. Run the script from your terminal:
   ```bash
   python chatbot.py
