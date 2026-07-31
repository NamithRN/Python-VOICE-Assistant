#Python AI Assistant
 
 
 
 Here’s how to run the Voice Assistant you’ve created, step‑by‑step.
  (The commands assume you are in the project root)

  ———

  ### 1. Prepare a clean environment

  You already have a virtual environment (venv) created earlier.
  If it’s missing or you want a fresh one, run:

  # Use the Python that comes with the uv managed installation
  & "C:\Users\user\AppData\Roaming\uv\python\cpython-3.11-windows-x86_64-none\python.exe" -m venv venv

  ### 2. Activate the virtual environment

  .\venv\Scripts\activate

  Your prompt should now show (venv).

  ### 3. Install the required packages

  Inside the activated venv, install from requirements.txt:

  pip install --timeout 300 -r requirements.txt

  If you still see timeouts, try installing packages one‑by‑one (e.g., pip install speechrecognition==3.10.0, then pip install pyttsx3==2.90, etc.).

  > Note: The requirements.txt you created lists:
  >
  > speechrecognition==3.10.0
  > pyttsx3==2.90
  > requests==2.32.3
  > python-dotenv==1.0.1
  > pyaudio==0.2.14

  ### 4. Set up your NVIDIA API key

  Create a file named .env in the same folder as voice_assistant.py with the following content (replace the key if you have a different one):

  NVIDIA_API_KEY= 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

  ### 5. Run the assistant

  python voice_assistant.py

  You should see output like:

  Voice Assistant started. Say 'exit' or 'quit' to stop.
  Assistant: Hello! I am your voice assistant. How can I help you today?
  Adjusting for ambient noise... done.
  Listening... (speak now)

  Speak into your microphone; the assistant will transcribe your speech, send it to the NVIDIA NIM chat API, and speak the reply back.

  ### 6. To stop

  Say “exit”, “quit”, “stop”, or “goodbye”, or press Ctrl +C in the console.

  ———

  #### Troubleshooting tips

   Symptom                                             Likely cause                                        Fix
  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   Missing required package: speech_recognition        Packages not installed in the active environment    Re‑run pip install -r requirements.txt inside
                                                                                                           the activated venv.
  ──────────────────────────────────────────────────  ──────────────────────────────────────────────────  ──────────────────────────────────────────────────
   Could not request results from speech               No microphone access or PyAudio not working         Ensure your microphone is enabled and try
   recognition service                                                                                     reinstalling pyaudio (pip install --force-
                                                                                                           reinstall pyaudio==0.2.14).
  ──────────────────────────────────────────────────  ──────────────────────────────────────────────────  ──────────────────────────────────────────────────
   API errors (401/403)                                Invalid or missing NVIDIA API key                   Verify the .env file contains the exact key and
                                                                                                           that load_dotenv() is called (it is in the
                                                                                                           script).
  ──────────────────────────────────────────────────  ──────────────────────────────────────────────────  ──────────────────────────────────────────────────
   Slow install / timeouts                             Network or large wheel downloads                    Use --timeout 300 or install packages
                                                                                                           individually; you can also use pre‑built wheels
                                                                                                           from https://www.lfd.uci.edu/~gohlke/pythonlibs#
                                                                                                           (download matching .whl and install with pip
                                                                                                           install path\to\wheel.whl).

  ———

  If you prefer to use the lib directory you already created (instead of a venv), you can run:

  $env:PYTHONPATH = "
  python voice_assistant.py

  But the venv method is cleaner and recommended.

  That’s it! Your voice assistant is ready to chat. Enjoy! 🚀
