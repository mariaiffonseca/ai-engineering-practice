import anthropic
import json
from dotenv import load_dotenv

load_dotenv(".env")
client = anthropic.Anthropic()

# The tools array tells Claude what's available:
# a name, a description, and a JSON schema for the inputs.
tools = [
    {
        "name": "search_jobs",
        "description": "Search a list of job postings. Returns the jobs that match all the given filters. Omit a filter to not restrict by it.",
        "input_schema": {
            "type": "object",
            "properties": {
                "work_mode": {
                    "type": "string",
                    "enum": ["remote", "hybrid", "onsite"],
                    "description": "Where the work is done.",
                },
                "seniority": {
                    "type": "string",
                    "enum": ["junior", "mid", "senior"],
                    "description": "The seniority level of the position.",
                },
                "keyword": {
                    "type": "string",
                    "description": "A keyword to search for in the job title or description.",
                }
            },
            "required": [],
        },
    }
]

def search_jobs(work_mode = None, seniority = None, keyword = None):
    with open("data/jobs.json", encoding = "utf-8") as f:
        jobs = json.load(f)

    results = []
    for job in jobs:
        if work_mode and job["work_mode"] != work_mode:
            continue
        if seniority and job["seniority"] != seniority:
            continue
        if keyword and keyword.lower() not in job["title"].lower():
            continue
        results.append(job)

    return results

def run_tool(name, tool_input):
    if name == "search_jobs":
        return search_jobs(
            work_mode = tool_input.get("work_mode"),
            seniority = tool_input.get("seniority"),
            keyword = tool_input.get("keyword")
        )
    raise ValueError(f"Unknown tool: {name}")

messages = [
    {"role": "user", "content": "Which junior remote data jobs are there?"},
    {"role": "user", "content": "Which senior remote ai jobs are there?"}
]