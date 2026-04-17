# Copilot Instructions for AI Agents

## Project Overview
This is a simple Flask-based chatbot web application. The main files are:
- `app.py`: Flask app entry point, defines routes and chatbot logic.
- `chatbot.py`: (Purpose not yet analyzed; see file for details if needed.)

## Architecture & Data Flow
- The app uses Flask to serve a web interface (`/` route) and a chatbot API endpoint (`/get`).
- User messages are sent via POST to `/get` as JSON (`{"msg": ...}`), and the server responds with a JSON reply.
- Chatbot responses are selected from a hardcoded dictionary (`responses`) using simple keyword matching.
- The web UI is rendered from `index.html` (template file not present in this context).

## Developer Workflows
- **Run the app locally:**
  ```sh
  python app.py
  ```
  or
  ```sh
  flask run
  ```
  (Ensure Flask is installed: `pip install flask`)
- **Debugging:**
  - The app runs in debug mode by default (`app.run(debug=True)`).
  - Errors and reloads are shown in the terminal.
- **No tests or build steps** are present in the current codebase.

## Project-Specific Patterns
- **Response logic:**
  - All chatbot logic is in `app.py` under the `/get` route.
  - Responses are matched by checking if any key in `responses` is a substring of the lowercased user message.
  - If no match, a default reply is returned.
- **Extending responses:**
  - To add new chatbot replies, update the `responses` dictionary in `app.py`.
- **Templates:**
  - The app expects an `index.html` template in a `templates/` directory (not present in this context).

## External Dependencies
- Only Flask is required (`pip install flask`).
- No database or external API integration is present.

## Conventions
- All logic is in `app.py` (single-file app pattern).
- Use JSON for client-server communication.
- Keep response logic simple and readable.

## Example: Adding a New Response
To add a new keyword and response:
```python
responses = {
    ...
    "thanks": ["You're welcome!", "No problem!"],
}
```

---

If you add new files or major features, update this file to document new patterns or workflows.
