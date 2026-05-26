# Workflow

## Overview

This workflow explains how the two AI agents process Jira data and generate AI-assisted Agile delivery recommendations.

---

# Agent 1 – AI Delivery Intelligence Agent Workflow

1. Jira sprint and delivery data is collected.
2. Ticket status, blockers, dependencies, and sprint progress are analyzed.
3. Delivery metrics are reviewed.
4. OpenAI GPT-4o-mini generates delivery insights.
5. Sprint risks and blockers are identified.
6. AI-generated sprint recommendations are prepared.
7. Scrum Master or Delivery Lead reviews the recommendations before taking action.

---

# Agent 2 – AI Backlog User Story Review Agent Workflow

1. Jira user story data is collected.
2. Story description and acceptance criteria are extracted.
3. Python logic validates story completeness.
4. OpenAI GPT-4o-mini reviews clarity, risks, and sprint readiness.
5. The agent generates a story quality score and improvement suggestions.
6. AI-generated review comments are prepared for Jira.
7. Product Owner or Scrum Master reviews the feedback before using it in backlog refinement.

---

# Human Review Step

AI-generated recommendations are not final decisions.

Human reviewers can:
- accept the recommendation,
- edit the recommendation,
- reject the recommendation,
- or override it completely.

Final responsibility remains with the Agile team.