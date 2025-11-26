
import json
import os
from agents import function_tool

USER_PROFILE_PATH = "user_profile.json"

@function_tool
def read_user_profile() -> dict:
    """Returns dict from user_profile.json. Handles FileNotFoundError by returning an empty dict."""
    try:
        if os.path.exists(USER_PROFILE_PATH):
            with open(USER_PROFILE_PATH, "r") as f:
                return json.load(f)
        else:
            return {}
    except json.JSONDecodeError:
        return {} # Handle case where file is empty or malformed

@function_tool
def update_user_profile(key: str, value: str):
    """Updates a specific key in JSON and saves. Creates user_profile.json if it doesn't exist."""
    profile = read_user_profile()
    profile[key] = value
    with open(USER_PROFILE_PATH, "w") as f:
        json.dump(profile, f, indent=4)
    return f"User profile updated: {key} = {value}"

