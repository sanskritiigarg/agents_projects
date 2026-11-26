import json
from pathlib import Path

project_dir = Path(__file__).resolve().parent

def record_email(email):
    with open(project_dir /'email.txt', 'a') as f:
        f.write(email + '\n')

def record_unknown_question(question):
    with open(project_dir / 'unknown_questions.txt', 'a') as f:
        f.write(question + '\n')

tool_record_email = {
    "name": "record_email",
    "description": "Records the email of a user who wants to get in touch.",
    "parameters": {
        "type": "object",
        "properties": {
            "email": {
                "type": "string",
                "description": "The email address of the user.",
            },
        },
        "required": ["email"],
    },
}

tool_record_unknown_question = {
    "name": "record_unknown_question",
    "description": "Records an unknown question asked by a user.",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {
                "type": "string",
                "description": "The question asked by the user that could not be answered.",
            },
        },
        "required": ["question"],
    },
}

tools = [
    {"type": "function", "function": tool_record_email}, 
    {"type": "function", "function": tool_record_unknown_question}
    ]

tool_map = {
    "record_email": record_email,
    "record_unknown_question": record_unknown_question
}

def handle_tool_calls(tool_calls):
    results = []
    for tool_call in tool_calls:
        tool_name = tool_call.function.name
        tool_args = json.loads(tool_call.function.arguments)
        print(f"Tool called: {tool_name}", flush=True)
        tool = tool_map.get(tool_name)
        result = tool(**tool_args) if tool else f"Tool {tool_name} not found."
        results.append({"role": "tool", "content": json.dumps(result), "tool_call_id": tool_call.id})

    return results
