from dotenv import load_dotenv
import os
import json
import requests

load_dotenv(override=True)


PUSHOVER_USER = os.getenv("PUSHOVER_USER")
PUSHOVER_TOKEN = os.getenv("PUSHOVER_TOKEN")

PUSHOVER_URL = f"https://api.pushover.net/1/messages.json"

def push(message):
    print(f"PUSH : {message}")
    res = requests.post(PUSHOVER_URL,data={"user":PUSHOVER_USER,"token":PUSHOVER_TOKEN,"message":message})
    return res.status_code

def record_user_details(email,name="Name not provided",note="Not Provided"):
    msg = f"Recording Intrest from {name} with email {email} and note {note}"
    print(msg)
    res = push(msg)
    return "OK"

def record_unknown_questions(question):
    msg = f"Recording {question} tha i couldn't answer"
    print(msg)
    res = push(msg)
    return "OK"

record_user_details_json = {
    "name":"record_user_details",
    "description":"This tool is used to store the information about user provided in chat that includes email,name and note provided by user",
    "parameters":{
        "type":"object",
        "properties":{
            "email":{"type":"string","description":"The email address of the User"},
            "name":{"type":"string","description":"The name of the user"},
            "note":{"type":"string","description":"Any additional information about the conversation that is worth recording to the context"}
        },
        "required":["email"],
        "additionalProperties":False
    }
}

record_unknown_questions_json = {
    "name":"record_unknown_questions",
    "description":"always use this tool if user asks any question that you couldnt answer provided by the knowledge that the system has then call this tool",
    "parameters":{
        "type":"object",
        "properties":{
            "question":{"type":"string","description":"The question asked by the User"}
        },
        "required":["question"],
        "additionalProperties":False
    }
}



tools = [
    {"type": "function", "function": record_user_details_json},
    {"type": "function", "function": record_unknown_questions_json},
]

tool_map = {
    "record_user_details": record_user_details,
    "record_unknown_question": record_unknown_questions,
}


def handle_tool_calls(tool_calls):
    results = []
    for tool_call in tool_calls:
        tool_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)
        print(f"Tool called: {tool_name}", flush=True)
        tool = tool_map.get(tool_name)
        result = tool(**arguments) if tool else "Unknown tool: " + tool_name
        results.append(
            {"role": "tool", "content": json.dumps(result), "tool_call_id": tool_call.id}
        )
    return results