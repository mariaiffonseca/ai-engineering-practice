import anthropic
import json
from dotenv import load_dotenv

load_dotenv(".env")
client = anthropic.Anthropic()

MODEL = "claude-sonnet-5"
JOBS_FILE = "data/jobs.json"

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
                    "enum": ["remote", "hybrid"],
                    "description": "Where the work is done.",
                },
                "seniority": {
                    "type": "string",
                    "enum": ["junior", "mid", "senior"],
                    "description": "The seniority level of the position.",
                },
                "keyword": {
                    "type": "string",
                    "description": "Word or phrase to look for in the job title (exact text match, no synonyms). If a search returns nothing, try related terms, e.g. 'machine learning' for 'AI'.",
                }
            },
            "required": [],
        },
    },
    {
        "name": "job_details",
        "description": "Get details about a specific job posting.",
        "input_schema": {
            "type": "object",
            "properties": {
                "job_id": {
                    "type": "integer",
                    "description": "The ID of the job to retrieve details for. This value comes from search_jobs.",
                }
            },
            "required": ["job_id"],
        },
    }
]

def load_jobs():
    with open(JOBS_FILE, encoding = "utf-8") as f:
        return json.load(f)

def search_jobs(work_mode = None, seniority = None, keyword = None):
    jobs = load_jobs()

    results = []
    for job in jobs:
        if work_mode and job["work_mode"] != work_mode:
            continue
        if seniority and job["seniority"] != seniority:
            continue
        if keyword and keyword.lower() not in job["title"].lower():
            continue
        results.append({
            "id": job["id"],
            "title": job["title"],
            "company": job["company"],
            "location": job["location"],
            "work_mode": job["work_mode"],
            "seniority": job["seniority"]
        })

    return results

def job_details(job_id):
    jobs = load_jobs()

    for job in jobs:
        if job["id"] == job_id:
            return job

    raise ValueError(f"Job not found: {job_id}")

def run_tool(name, tool_input):
    if name == "search_jobs":
        return json.dumps(search_jobs(
            work_mode = tool_input.get("work_mode"),
            seniority = tool_input.get("seniority"),
            keyword = tool_input.get("keyword")
        ), ensure_ascii = False)
    elif name == "job_details":
        job = job_details(tool_input.get("job_id"))
        return json.dumps(job, ensure_ascii = False)
    raise ValueError(f"Unknown tool: {name}")

def ask(question):
    messages = [{"role": "user", "content": question}]

    # The agent loop. Each iteration sends messages to Claude
    # and switches on the response's stop reason.
    while True:
        response = client.messages.create(
            model = MODEL,
            max_tokens = 1024,
            tools = tools,
            messages = messages
        )

        print(f"Stop reason: {response.stop_reason}")

        if response.stop_reason == "end_turn":
            # Claude is done. Print the final text and break.
            for block in response.content:
                if block.type == "text":
                    print(block.text)
            break

        elif response.stop_reason == "tool_use":
            # Find the tool use blocks in the response and run each one.
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    try:
                        result = run_tool(block.name, block.input)
                        is_error = False
                    except Exception as e:
                        print(f"Error occurred while running tool {block.name}: {e}")
                        result = json.dumps({"error": str(e)})
                        is_error = True
                    
                    print(f"Tool call: {block.name} {block.input} -> {result}")
                    tool_results.append(
                        {
                            "type": "tool_result",
                            "tool_use_id": block.id,
                            "content": result,
                            "is_error": is_error
                        }
                    )


            # Push the assistant's response and our tool results
            # back into messages, then loop again so Claude can answer.
            messages.append({"role": "assistant", "content": response.content})
            messages.append({"role": "user", "content": tool_results})

        else:
            # Any other stop reason, such as max_tokens or refusal.
            # Nothing in messages has changed, so stop here. Looping
            # again would pay for the same request over and over.
            print(f"Stopped early: {response.stop_reason}")
            break

questions = [
    "Which junior remote data jobs are there?",
    "Which senior remote ai jobs are there?",
    "What is RAG?",
    "Is it hard to find a junior job?",
    "What are the requirements for the senior remote machine learning job?",
    "Give me the details of job 99."
]

if __name__ == "__main__":
    for question in questions:
        print(f"\n=== {question}")
        ask(question)
