```markdown
# Myth or Fact? — Claim Verification Agent

An AI-powered **claim verification agent** built with **Google ADK**, **Gemini**, and deployed on **Cloud Run**.

This project was created for the **Hack2Skill organized GenAI Academy APAC Edition - Cohort 1 Challenge** under:

## Track 1 — Build and deploy AI agents using Gemini, ADK, and Cloud Run

---

## Live Deployment

**Cloud Run URL:**  
https://claim-verification-agent-401541357067.europe-west1.run.app/

---

## Project Overview

**Myth or Fact?** is a single AI agent that accepts a user claim, researches it using Wikipedia, and returns a structured verdict:

- ✅ **FACT**
- ❌ **MYTH**
- ⚠️ **PARTIALLY TRUE**

Along with the verdict, the agent also provides:
- a short explanation
- evidence-backed reasoning
- a related “Did You Know?” fact

This project satisfies the challenge requirement of building **one ADK-based Gemini agent** that performs **one clearly defined task** and is deployed as an **HTTP-callable Cloud Run service**.

---

## Problem Statement

Build and deploy a single AI agent using **ADK** and **Gemini** that is hosted on **Cloud Run** and performs **one clearly defined task**.

The agent must:
- be implemented using ADK
- use a Gemini model for inference
- perform one simple capability
- accept an input request
- return a valid response through an HTTP endpoint

This is a mini project focused on **agent structure and deployment**, not complex logic.

---

## Our Chosen Capability

### Claim Verification

The agent takes a user statement such as:

- “Humans only use 10% of their brain.”
- “The Great Wall of China is visible from space.”
- “Goldfish have a 3-second memory.”

It then:
1. stores the claim
2. researches relevant information using Wikipedia
3. analyzes the evidence
4. returns a verdict with explanation

---

## Why This Project?

Most simple AI agent demos focus on:
- summarization
- classification
- question answering

This project adds uniqueness by combining:
- **classification**
- **tool use**
- **structured reasoning**
- **evidence-based response generation**

So instead of only answering, it **verifies**.

---

## Features

- Built using **Google ADK**
- Uses **Gemini** for inference
- Uses **Wikipedia** as an external research tool
- Multi-step pipeline with **SequentialAgent**
- Shared state using **ToolContext**
- Deployable and callable via **HTTP endpoint**
- Hosted on **Google Cloud Run**
- Includes **Cloud Logging** for observability

---

## Agent Workflow

### Process Flow

1. User sends a claim
2. Root agent receives it
3. Claim is saved in state
4. Research agent queries Wikipedia
5. Evidence is stored in state
6. Verdict agent analyzes evidence
7. Final answer is returned to the user

### Simple Flow Diagram

```text
User Claim
   │
   ▼
Root Agent
   │
   ▼
Save Claim to State
   │
   ▼
Research Agent
   │
   ▼
Wikipedia Tool
   │
   ▼
Evidence Collected
   │
   ▼
Verdict Agent
   │
   ▼
Final Response:
FACT / MYTH / PARTIALLY TRUE
```

---

## Tech Stack

- **Python**
- **Google ADK**
- **Gemini**
- **Google Cloud Run**
- **Google Cloud Logging**
- **LangChain Community Tools**
- **WikipediaQueryRun**
- **WikipediaAPIWrapper**
- **dotenv**

---

## Repository Structure

```text
.
├── agent.py
├── __init__.py
├── requirements.txt
├── README.md
├── .env
└── screenshots/
```

---

## Core ADK Components Used

This project uses the original ADK architecture style:

- `Agent`
- `SequentialAgent`
- `ToolContext`
- `LangchainTool`

### Agents Included

- **Root Agent**  
  Greets the user, accepts input, and routes the workflow

- **Research Agent**  
  Uses Wikipedia to gather evidence for the claim

- **Verdict Agent**  
  Classifies the claim and formats the final answer

---

## Example Prompts

You can test the agent using prompts like:

- `Humans only use 10% of their brain.`
- `Goldfish have a 3-second memory.`
- `The Great Wall of China is visible from space.`
- `Lightning never strikes the same place twice.`
- `Bats are blind.`
- `Cracking your knuckles causes arthritis.`

---

## Example Output Format

```text
🔎 CLAIM: Humans only use 10% of their brain.

🏷️ VERDICT: ❌ MYTH

📖 EXPLANATION:
Neuroscience research and brain imaging studies show that humans use many parts of the brain throughout the day. While not all regions are equally active at once, the claim that only 10% is used is not scientifically supported.

💡 DID YOU KNOW:
Although the brain is only about 2% of body weight, it consumes around 20% of the body’s energy.
```

---

## Deployment

This agent is deployed on **Google Cloud Run**.

### Live Endpoint

https://claim-verification-agent-401541357067.europe-west1.run.app/

---

## How to Run Locally

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd <your-repo-folder>
```

### 2. Create virtual environment

```bash
python -m venv venv
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file:

```env
MODEL=gemini-2.0-flash
```

### 5. Run locally

Use the ADK/local serving setup you configured for your project.

---

## Cloud Run Deployment Steps

Below is a general deployment flow used for this project.

### 1. Build container image

```bash
gcloud builds submit --tag gcr.io/PROJECT_ID/claim-verification-agent
```

### 2. Deploy to Cloud Run

```bash
gcloud run deploy claim-verification-agent \
  --image gcr.io/PROJECT_ID/claim-verification-agent \
  --platform managed \
  --region europe-west1 \
  --allow-unauthenticated
```

### 3. Get deployed service URL

```bash
gcloud run services describe claim-verification-agent \
  --region europe-west1 \
  --format='value(status.url)'
```

---

## How This Meets the Challenge Criteria

### Requirement: Implemented using ADK
✅ Yes  
Built using `google.adk` with ADK-native agent structure.

### Requirement: Uses Gemini
✅ Yes  
Gemini is used as the inference model for all agent reasoning.

### Requirement: Performs one simple capability
✅ Yes  
The chosen capability is **claim verification/classification**.

### Requirement: Accepts input and returns response
✅ Yes  
The deployed service accepts a claim and returns a structured verdict.

### Requirement: Hosted on Cloud Run
✅ Yes  
Live deployment available at the Cloud Run URL above.

---

## Screenshots

Add your screenshots inside a `screenshots/` folder and reference them here.

### Suggested screenshots to include

- Home / API response screenshot
- Cloud Run deployment screenshot
- Example input/output screenshot
- Logs screenshot from Cloud Logging
- Terminal deployment screenshot

### Example markdown references

```markdown
![Cloud Run Deployment](screenshots/cloud-run-deployment.png)
![Example Response](screenshots/example-response.png)
![Cloud Logging](screenshots/cloud-logging.png)
```

---

## PPT / Presentation Reference

If you have prepared a PPT for this project, you can add it to the repository and link it here.

### Suggested section

```markdown
## Presentation Deck

Project PPT: [View Presentation](./docs/Myth_or_Fact_Presentation.pptx)
```

Or if hosted externally:

```markdown
## Presentation Deck

Project PPT: [View Presentation](https://your-ppt-link-here)
```

---

## References

### Challenge Track
**Track 1 — Build and deploy AI agents using Gemini, ADK, and Cloud Run**

### Codelabs
- Build and deploy an ADK agent on Cloud Run
- Building AI Agents with ADK: The Foundation

### Optional Skills Lab
- Connect to Remote Agents with ADK and the Agent2Agent (A2A) SDK

---

## Submission Context

This project was built for:

**Hack2Skill organized challenges on GenAI Academy APAC Edition**  
**Cohort 1 Challenge**  
**Track 1 — Build and deploy AI agents using Gemini, ADK, and Cloud Run**

---

## Future Improvements

- Add confidence scoring
- Support multiple knowledge sources
- Add citation formatting
- Add custom UI frontend
- Expand beyond Wikipedia into general fact-check pipelines

---

## Author

Add your name, GitHub, and contact details here.

```markdown
## Author
N Mohammed Sohaib  
GitHub: https://github.com/suhaif314
```

