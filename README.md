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
