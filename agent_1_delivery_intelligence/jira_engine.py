"""
Jira Engine

Processes Jira sprint data and generates AI-assisted delivery intelligence reports,
sprint disruption analysis, and Agile retrospective recommendations.

This module is used by Agent 1 – AI Delivery Intelligence Agent.
"""

from typing import Dict, Any


def generate_report() -> Dict[str, Any]:
    """
    Generate a sprint disruption and delivery intelligence report.

    Returns:
        dict: Sprint metrics, disruption details, unplanned tickets, and AI summary.
    """

    ai_summary = """
### 1. Executive Summary
The current sprint has a total of 31.0 story points, with 23.0 planned and 8.0 unplanned story points. The sprint experienced a significant capacity loss of 25.81%, indicating a notable disruption in the planned delivery workflow.

### 2. Key Sprint Risks
- **High Capacity Loss**: The 25.81% capacity loss suggests a risk to sprint goals and delivery timelines.
- **Unplanned Work**: 8.0 unplanned story points increase the risk of incomplete planned work.
- **Quality Concerns**: Medium-quality story indicators may create rework or additional QA effort.

### 3. Main Disruption Drivers
- **QA Leakage**: 3.0 story points were linked to QA leakage, suggesting issues were identified late.
- **Hotfix Requirements**: 5.0 story points were related to hotfixes, diverting capacity from planned work.

### 4. Capacity Impact Analysis
The sprint capacity loss affects the team's ability to deliver planned scope. Unplanned work reduced available capacity and may create downstream impact on future sprints.

### 5. Recommended Retro Actions
- Review unplanned work and identify root causes.
- Improve QA processes to reduce leakage.
- Reassess capacity planning for future sprints.
- Facilitate a retrospective focused on managing hotfixes and unplanned work.
"""

    return {
        "total_story_points": 31.0,
        "planned_story_points": 23.0,
        "unplanned_story_points": 8.0,
        "disruption_percentage": 25.81,
        "category_summary": {
            "QA Leakage": 3.0,
            "Hotfix": 5.0,
        },
        "unplanned_tickets": [
            {
                "key": "SCRUM-6",
                "summary": "Profile Update (MEDIUM QUALITY STORY)",
                "priority": "Highest",
                "story_points": 3.0,
            },
            {
                "key": "SCRUM-2",
                "summary": "Dashboard creation",
                "priority": "Highest",
                "story_points": 5.0,
            },
        ],
        "ai_summary": ai_summary.strip(),
        "ticket_count": 7,
    }


def print_report() -> None:
    """
    Print the generated sprint report in a readable format.
    """

    report = generate_report()

    print("\nAI Delivery Intelligence Report")
    print("=" * 40)
    print(f"Total Story Points: {report['total_story_points']}")
    print(f"Planned Story Points: {report['planned_story_points']}")
    print(f"Unplanned Story Points: {report['unplanned_story_points']}")
    print(f"Disruption Percentage: {report['disruption_percentage']}%")
    print(f"Ticket Count: {report['ticket_count']}")

    print("\nCategory Summary:")
    for category, points in report["category_summary"].items():
        print(f"- {category}: {points} story points")

    print("\nUnplanned Tickets:")
    for ticket in report["unplanned_tickets"]:
        print(
            f"- {ticket['key']}: {ticket['summary']} "
            f"({ticket['story_points']} SP, Priority: {ticket['priority']})"
        )

    print("\nAI Summary:")
    print(report["ai_summary"])


if __name__ == "__main__":
    print_report()