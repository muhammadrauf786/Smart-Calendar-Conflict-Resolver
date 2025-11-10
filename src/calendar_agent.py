import argparse
import json
import os
import sys

try:
    import openai
except ImportError:
    openai = None

def load_schedule(filepath: str) -> list:
    try:
        with open(filepath, 'r') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading schedule: {e}")
        sys.exit(1)

def resolve_conflict(schedule: list, new_meeting: str) -> list:
    if not openai:
        print("OpenAI not installed, returning unmodified schedule.")
        return schedule
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        print("OPENAI_API_KEY not set, returning unmodified schedule.")
        return schedule

    openai.api_key = api_key
    
    schedule_json = json.dumps(schedule, indent=2)
    
    prompt = f"""You are an executive scheduling assistant.
Here is my current schedule in JSON format:
{schedule_json}

I need to schedule a new high-priority meeting: "{new_meeting}".

Your task:
1. Identify any time overlaps.
2. If there's a conflict with a "Low" priority meeting, you may shift it to a later time today or cancel it.
3. If there's a conflict with a "High" priority meeting, you must find a different free slot for the new meeting.
4. Ensure absolutely NO OVERLAPPING times in the final output.
5. Return ONLY a valid JSON array representing the new updated schedule.

Output MUST be valid JSON only. Do not wrap it in markdown. Do not provide explanations.
"""
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a highly logical and accurate scheduling agent."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=600
        )
        
        resp_text = completion.choices[0].message.content.strip()
        if resp_text.startswith("```json"): resp_text = resp_text[7:]
        if resp_text.startswith("```"): resp_text = resp_text[3:]
        if resp_text.endswith("```"): resp_text = resp_text[:-3]
            
        return json.loads(resp_text.strip())
    except Exception as e:
        print(f"AI Error resolving schedule: {e}")
        return schedule

def main():
    parser = argparse.ArgumentParser(description="AI Schedule Planner Agent")
    parser.add_argument("--schedule", type=str, required=True, help="Path to current schedule JSON file")
    parser.add_argument("--new-meeting", type=str, required=True, help="Description and time of the new meeting")
    args = parser.parse_args()

    print(f"[*] Loading current schedule from {args.schedule}...")
    current_schedule = load_schedule(args.schedule)
    
    print(f"[*] New Meeting Request: '{args.new_meeting}'")
    print("[*] Analyzing schedule and resolving conflicts via AI...\n")
    
    new_schedule = resolve_conflict(current_schedule, args.new_meeting)
    
    print("==================================================")
    print("               PROPOSED SCHEDULE")
    print("==================================================")
    print(json.dumps(new_schedule, indent=2))

if __name__ == "__main__":
    main()
