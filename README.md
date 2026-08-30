# Cinematic Production Agent

Built for the **All Things Agentic Hackathon** (Taskmaster track) by [Devpost/Google](https://devpost.com).

## The problem

Producing an episode of an AI-animated series (like the Amara Series, a Faith Cinematic short-video series) is a manual, multi-step chore: write character-consistent scene prompts, write dialogue, plan shots, track continuity with previous episodes, then write a hook/caption/hashtags for posting. All of this is normally done by hand, one step at a time, with no memory carried between episodes except what's in the creator's head.

## What this agent does

Given a short episode brief (series name, episode title, idea), the **Cinematic Production Agent** autonomously:

1. Checks Firestore for an existing character bible for the series.
2. If none exists, invents one (character appearance, personality, world rules) and saves it — so future episodes stay consistent automatically.
3. Breaks the episode into 4–6 scenes.
4. Writes a cinematic generation prompt, dialogue, and camera/shot direction for each scene.
5. Writes a hook, caption, and hashtags for posting.
6. Saves the full episode package back to Firestore, building a persistent production record of the series over time.

No manual intervention is required between steps — one brief in, a full production package out.

## Architecture

See `architecture-diagram.png`.

- **Model:** Gemini 3.5 Flash, via the Gemini API (Google AI Studio)
- **Agent framework:** Google ADK (Agent Development Kit)
- **Cloud infrastructure:** Firestore (via Firebase), used as persistent memory for character bibles and episode history

## Repo contents

- `agent.py` — the main agent: tools (Firestore read/write) + ADK agent + runner
- `test_firestore.py` — a standalone script confirming Firestore connectivity
- `hello_agent.py` — a minimal script confirming the Gemini API key works
- `architecture-diagram.png` — system architecture diagram

## Setup (spin-up instructions)

### 1. Get a Gemini API key
Go to [aistudio.google.com](https://aistudio.google.com), sign in, click **Get API key**, and generate a free key. No billing account required.

### 2. Set up Firestore (via Firebase, free tier)
1. Go to [console.firebase.google.com](https://console.firebase.google.com) and create a project.
2. Build → Firestore Database → Create database → Start in test mode.
3. Project settings → Service accounts → Generate new private key. Save the downloaded JSON as `firebase-key.json` in this folder. **Do not commit this file** — it's already excluded via `.gitignore`.

### 3. Install dependencies
```bash
pip install google-adk google-genai firebase-admin
```

### 4. Set your API key as an environment variable
```bash
# Windows
setx GEMINI_API_KEY "your-key-here"

# Mac/Linux
export GEMINI_API_KEY="your-key-here"
```

### 5. Run it
```bash
python agent.py
```

Edit the `episode_brief` variable at the bottom of `agent.py` to try your own episode idea.

## Findings & learnings

- Using Google AI Studio's free-tier API key (instead of Vertex AI) and Firebase's free Firestore tier (instead of Cloud Run) made it possible to build and prove a fully functional Google Cloud–backed agent with zero billing setup — useful for creators in regions where Google Cloud's postpaid billing isn't available.
- Letting the agent build its own character bible when none exists, rather than requiring pre-structured input, made the workflow genuinely autonomous rather than a fill-in-the-blanks generator.
- Firestore doubling as both configuration (character bible) and growing history (episode archive) means the agent's output quality and consistency should improve as more episodes are produced, without any code changes.

## Built by

Michael Adashu (VisionAI Africa) — Taskmaster track.
