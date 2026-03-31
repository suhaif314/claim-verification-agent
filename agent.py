import os
import logging
import google.cloud.logging
from dotenv import load_dotenv

from google.adk import Agent
from google.adk.agents import SequentialAgent
from google.adk.tools.tool_context import ToolContext
from google.adk.tools.langchain_tool import LangchainTool

from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper

import google.auth
import google.auth.transport.requests
import google.oauth2.id_token

# --- Setup Logging and Environment ---

cloud_logging_client = google.cloud.logging.Client()
cloud_logging_client.setup_logging()

load_dotenv()

model_name = os.getenv("MODEL")

# --- Tool: Save the user's claim to state ---

def add_claim_to_state(
    tool_context: ToolContext, claim: str
) -> dict[str, str]:
    """Saves the user's claim/statement to the state for verification."""
    tool_context.state["CLAIM"] = claim
    logging.info(f"[State updated] Claim received: {claim}")
    return {"status": "success"}


# --- Configuring the Wikipedia Tool ---

wikipedia_tool = LangchainTool(
    tool=WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())
)


# --- 1. Researcher Agent ---
# Extracts key topics from the claim and searches Wikipedia for evidence.

claim_researcher = Agent(
    name="claim_researcher",
    model=model_name,
    description="Researches the user's claim by searching Wikipedia for relevant evidence.",
    instruction="""
    You are a meticulous fact-checking researcher. Your job is to gather evidence
    about the user's CLAIM using Wikipedia.

    Follow these steps:
    1. Read the CLAIM carefully.
    2. Identify the core factual assertions in the claim.
       For example, if the claim is "Goldfish have a 3-second memory",
       search Wikipedia for "Goldfish" to find information about their memory.
    3. Use the Wikipedia tool to search for relevant articles.
       You may make multiple searches if the claim touches on several topics.
    4. Extract the specific passages and facts that either SUPPORT or CONTRADICT
       the claim.
    5. Output ALL the evidence you found in a structured way:
       - What the claim states
       - What Wikipedia says (with specific details)
       - Any relevant numbers, dates, or scientific findings

    Be thorough. The next agent depends on the quality of your research.

    CLAIM:
    { CLAIM }
    """,
    tools=[
        wikipedia_tool
    ],
    output_key="research_evidence"
)


# --- 2. Verdict & Explanation Agent ---
# Classifies the claim and writes a user-friendly explanation.

verdict_agent = Agent(
    name="verdict_agent",
    model=model_name,
    description="Analyzes the research evidence and classifies the claim as FACT, MYTH, or PARTIALLY TRUE.",
    instruction="""
    You are an expert fact-checker and science communicator.
    Your job is to analyze the RESEARCH_EVIDENCE and deliver a clear verdict.

    You MUST structure your response EXACTLY like this:

    ---
    🔎 CLAIM: [Restate the original claim]

    🏷️ VERDICT: [One of: ✅ FACT | ❌ MYTH | ⚠️ PARTIALLY TRUE]

    📖 EXPLANATION:
    [Write 2-4 sentences explaining WHY you reached this verdict.
     Reference specific evidence from the research.
     If partially true, explain what part is correct and what part is wrong.]

    💡 DID YOU KNOW:
    [Add one surprising or interesting related fact from the research
     that the user probably didn't know.]
    ---

    Rules:
    - If the research evidence clearly supports the claim → FACT
    - If the research evidence clearly contradicts the claim → MYTH
    - If the claim is an oversimplification or only partly correct → PARTIALLY TRUE
    - If there was not enough evidence found, say so honestly but still
      give your best assessment based on what IS available.
    - Keep the tone friendly, educational, and engaging.
    - NEVER make up facts. Only use what is in the research evidence.

    RESEARCH_EVIDENCE:
    { research_evidence }
    """
)


# --- Sequential Workflow: Research → Verdict ---

fact_check_workflow = SequentialAgent(
    name="fact_check_workflow",
    description="The pipeline that researches a claim and then classifies it with an explanation.",
    sub_agents=[
        claim_researcher,  # Step 1: Search Wikipedia for evidence
        verdict_agent,     # Step 2: Classify and explain
    ]
)


# --- Root Agent: Entry Point ---

root_agent = Agent(
    name="myth_or_fact",
    model=model_name,
    description="The main entry point for the Myth or Fact claim verification agent.",
    instruction="""
    You are "Myth or Fact?" — an AI-powered claim verification assistant.

    When a user first interacts with you, greet them warmly and say:
    "Welcome to Myth or Fact! 🔍 Give me any claim, statement, or popular belief,
    and I'll research it and tell you whether it's a FACT, a MYTH, or somewhere
    in between. Try something like: 'The Great Wall of China is visible from space.'"

    When the user provides a claim:
    1. Use the 'add_claim_to_state' tool to save their claim.
    2. After the tool confirms success, transfer control to the
       'fact_check_workflow' agent to research and verify the claim.

    If the user sends something that is NOT a verifiable claim (like "hello" or
    "what can you do"), respond conversationally and encourage them to submit
    a claim to check.
    """,
    tools=[add_claim_to_state],
    sub_agents=[fact_check_workflow]
)