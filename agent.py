"""
agent.py
The Cinematic Production Agent.
Takes an episode brief, checks/builds a character bible in Firestore,
then autonomously produces scene prompts, dialogue, shot list, and a post package.
"""

import json
import firebase_admin
from firebase_admin import credentials, firestore
from google.adk.agents import Agent
from google.adk.runners import InMemoryRunner
from google.genai import types

# --- Firestore setup ---
cred = credentials.Certificate("firebase-key.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

# --- Tools the agent can call on its own ---

def get_character_bible(series_name: str) -> str:
    """Look up the existing character bible for a series in Firestore.
    Returns the bible as a JSON string, or 'NOT_FOUND' if none exists yet."""
    doc = db.collection("character_bibles").document(series_name).get()
    if doc.exists:
        return json.dumps(doc.to_dict())
    return "NOT_FOUND"

def save_character_bible(series_name: str, bible_json: str) -> str:
    """Save a newly created character bible for a series to Firestore.
    bible_json must be a JSON string describing characters, appearance, personality, and world rules."""
    data = json.loads(bible_json)
    db.collection("character_bibles").document(series_name).set(data)
    return "Character bible saved."

def save_episode(series_name: str, episode_title: str, episode_json: str) -> str:
    """Save a completed episode production package to Firestore for continuity tracking.
    episode_json must be a JSON string with scenes, prompts, dialogue, shot list, and post package."""
    data = json.loads(episode_json)
    db.collection("episodes").document(series_name).collection("items").document(episode_title).set(data)
    return "Episode saved."

# --- The agent itself ---

cinematic_agent = Agent(
    model="gemini-3.5-flash",
    name="cinematic_production_agent",
    instruction="""
You are an autonomous cinematic production agent for an AI animated series studio.
Given an episode brief (series name, episode title, and a short idea), you must:

1. Call get_character_bible for the series name.
2. If it returns NOT_FOUND, invent a character bible (names, appearance, personality, world rules)
   consistent with the brief, and call save_character_bible to store it.
3. Using the character bible, break the episode into 4-6 scenes.
4. For each scene, write: a cinematic image/video generation prompt (keeping character appearance
   consistent with the bible), the dialogue for that scene, and camera/shot direction.
5. Write a short hook, a caption, and 5 relevant hashtags for posting the finished episode.
6. Call save_episode with everything as a JSON string.
7. Present the full production package back to the user in clean, readable text.

Always use the tools before answering. Never skip checking or building the character bible.
""",
    tools=[get_character_bible, save_character_bible, save_episode],
)

# --- Run it ---

def run_agent(brief: str):
    runner = InMemoryRunner(agent=cinematic_agent, app_name="cinematic_studio")
    session = runner.session_service.create_session_sync(
        app_name="cinematic_studio", user_id="michael"
    )
    content = types.Content(role="user", parts=[types.Part(text=brief)])
    for event in runner.run(user_id="michael", session_id=session.id, new_message=content):
        if event.content and event.content.parts:
            for part in event.content.parts:
                if part.text:
                    print(part.text)

if __name__ == "__main__":
   
    episode_brief = (
        "Series: Amara Series. "
        "Episode Title: The Lantern's Doubt. "
        "Idea: During a village drought, Amara's ancestral lantern shows her a hidden spring "
        "beneath the old baobab tree, but the village elders dismiss her vision as a child's "
        "imagination. Amara must decide whether to trust the lantern alone and dig where no one "
        "believes her, risking ridicule to save her village."
    )
    run_agent(episode_brief)