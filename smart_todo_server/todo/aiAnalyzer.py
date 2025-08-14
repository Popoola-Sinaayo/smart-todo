from openai import OpenAI
from typing import Dict, Any, List
import json

# Connect to LM Studio's local API
client = OpenAI(
    api_key="lm-studio",  # Dummy value, LM Studio ignores API key
    base_url="http://localhost:1234/v1"  # Make sure port matches LM Studio's local server
)

# Use the *exact* model name from LM Studio
MODEL_NAME = "qwen/qwen3-8b"


def call_ai(prompt):
    # Send a chat request
    print("................ Sending prompt to AI .................")
    resp = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
        {"role": "system", "content": "You are an assistant that must output strict JSON only (no commentary)."},
                {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )

    # Output the model's reply
    # print(resp.choices[0].message["content"])
    print(resp.choices[0].message.content)


def build_task_analyzer_prompt(task: Dict[str, Any],
                 daily_context: List[Dict[str, Any]],
                 user_prefs: Dict[str, Any],
                 current_task_load: Dict[str, Any]) -> str:
    """
    Build a prompt for the AI to prioritize a single task based on processed context.
    """
    schema = {
        "priority_score": "integer 0-100",
        "category": "string",
        "urgency_label": "High/Medium/Low",
        "suggested_deadline": "ISO8601 string (UTC)",
        "suggested_categories": "list of strings",
        "suggested_tags": "list of strings",
        "enhanced_description": "string",
        "explanations": "string (short)"
    }

    prompt = f"""
You are an AI that prioritizes a single task based on the provided CONTEXT.
Respond only with valid JSON exactly matching this schema:
{json.dumps(schema)}.

TASK:
{json.dumps(task)}

DAILY_CONTEXT (each entry has: source, content, processed_insights [High/Medium/Low]):
{json.dumps(daily_context)}

USER_PREFERENCES:
{json.dumps(user_prefs)}

CURRENT_TASK_LOAD: {json.dumps(current_task_load)}

Guidelines:
- Use processed_insights to strongly influence priority_score.
    High → 80–100
    Medium → 50–79
    Low → 0–49
- If multiple context items exist, use the highest processed_insights level as the main driver.
- Prioritize explicit deadlines found in content.
- If no deadline is explicit, estimate one based on workload and preferences.
- Suggest categories/tags based on the task and context.
- Provide a short explanation (2–3 sentences) justifying the score and deadline.

Return JSON only, no extra commentary.
"""
    return prompt

def build_task_sugestion_prompt(previous_tasks: List[Dict[str, Any]],
                             daily_context: List[Dict[str, Any]],
                             user_prefs: Dict[str, Any],
                             current_task_load: Dict[str, Any]) -> str:
    """
    Build a prompt for the AI to suggest the next best task or improvement
    based on historical tasks, current context, and user preferences.
    """
    schema = {
        "suggested_task_title": "string",
        "suggested_task_description": "string",
        "priority_score": "integer 0-100",
        "urgency_label": "High/Medium/Low",
        "suggested_deadline": "ISO8601 string (UTC)",
        "reasoning": "string (2–3 sentences)",
        "related_previous_tasks": "list of task IDs or titles",
        "suggested_categories": "list of strings",
        "suggested_tags": "list of strings"
    }

    prompt = f"""
You are an AI assistant that suggests the next best task for the user,
based on previous tasks, current daily context, user preferences, and current workload.

Respond only with valid JSON exactly matching this schema:
{json.dumps(schema)}.

PREVIOUS_TASKS (each entry has: id, title, description, status, completion_date, categories, tags):
{json.dumps(previous_tasks)}

DAILY_CONTEXT (each entry has: source, content, processed_insights [High/Medium/Low]):
{json.dumps(daily_context)}

USER_PREFERENCES:
{json.dumps(user_prefs)}

CURRENT_TASK_LOAD:
{json.dumps(current_task_load)}

Guidelines:
- Use patterns from PREVIOUS_TASKS to recommend something aligned with the user's goals and style.
- Factor in CONTEXT: if processed_insights has "High", strongly bias toward relevant suggestions.
- Respect USER_PREFERENCES for categories, working hours, and task types.
- Adjust urgency and deadline based on CURRENT_TASK_LOAD to avoid overload.
- Provide reasoning in 2–3 sentences, explaining why this suggestion fits now.
- Link related_previous_tasks to at least one relevant past task.

Return JSON only, no extra commentary.
"""
    return prompt
