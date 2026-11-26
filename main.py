from google import genai
from google.genai import errors
import json

client = genai.Client()


def organize_meeting_notes(notes):

    if not notes.strip():
        return {"error": "Meeting notes cannot be empty."}

    prompt = (
        "You are a professional meeting assistant. "
        "Analyze the meeting notes and return a JSON object "
        "with exactly these fields: "
        "summary (short meeting summary), "
        "key_decisions (list of decisions), "
        "action_items (list of objects containing task, owner, deadline), "
        "next_meeting (next meeting date or null). "
        "Use null for unknown owners or deadlines. "
        "Do not invent information missing from the notes. "
        f"Meeting notes: {notes}"
    )

    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config={"response_mime_type": "application/json"}
        )

        return json.loads(response.text)

    except json.JSONDecodeError:
        return {"error": "Gemini returned invalid JSON."}

    except errors.APIError:
        return {"error": "Gemini API request failed."}


meeting_notes = input("Enter meeting notes: ")

result = organize_meeting_notes(meeting_notes)

if "error" in result:
    print("\nError:", result["error"])
else:
    print("\nORGANIZED MEETING NOTES")
    print(json.dumps(result, indent=4))

    with open("meeting_notes.json", "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4)

    print("\nMeeting notes saved successfully!")