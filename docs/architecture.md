# System Architecture

## Overview

The project contains two AI-powered Agile delivery agents integrated with Jira-style Agile workflows.

The architecture follows a modular AI-assisted workflow pattern where Jira data is analyzed using Large Language Models (LLMs) and rule-based delivery analysis components.

---

# High-Level Architecture

```text
Jira Stories / Sprint Data
            │
            ▼
   Jira Extraction Layer
            │
            ▼
  Data Processing & Validation
            │
            ▼
 ┌──────────────────────────┐
 │ OpenAI GPT-4o-mini Layer │
 └──────────────────────────┘
            │
            ▼
 ┌──────────────────────────┐
 │ AI Analysis & Scoring    │
 └──────────────────────────┘
            │
            ▼
 ┌──────────────────────────┐
 │ Recommendation Engine    │
 └──────────────────────────┘
            │
            ▼
 Jira Comments / Sprint Insights

 Agent 1 – Delivery Intelligence Architecture
Inputs
Sprint data
Jira ticket status
Blockers
Dependencies
Sprint metrics
Delivery progress indicators
Processing
Delivery metrics analysis
Sprint health analysis
Risk scoring
Dependency detection
AI-generated delivery recommendations
Outputs
Sprint risk insights
Delivery health summaries
Dependency alerts
AI-generated recommendations
Agent 2 – Backlog Review Architecture
Inputs
Jira user stories
Acceptance criteria
Story descriptions
Priority labels
Sprint metadata
Processing
Acceptance-criteria validation
Story completeness analysis
Risk identification
Sprint readiness scoring
AI-generated backlog feedback
Outputs
User story quality score
Missing requirements alerts
Backlog refinement recommendations
AI-generated Jira review comments