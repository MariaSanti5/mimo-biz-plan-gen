"""
Helper functions for Business Plan Generator.
"""
import json
from typing import Optional


def format_currency(amount: float) -> str:
    return f"${amount:,.2f}"


def calculate_roi(investment: float, returns: float) -> float:
    if investment == 0:
        return 0.0
    return ((returns - investment) / investment) * 100


def format_percentage(value: float) -> str:
    return f"{value:.1f}%"


def validate_plan_data(data: dict) -> tuple:
    if not data.get("idea"):
        return False, "Business idea is required"
    if not data.get("target"):
        return False, "Target market is required"
    try:
        float(data.get("budget", 0))
    except (ValueError, TypeError):
        return False, "Budget must be a number"
    return True, ""


def generate_milestones(phases: list) -> list:
    milestones = []
    for i, phase in enumerate(phases, 1):
        milestones.append({
            "phase": i,
            "name": phase,
            "timeline": f"Month {(i - 1) * 3 + 1}-{i * 3}",
            "status": "planned"
        })
    return milestones


def export_plan_json(plan: dict, filename: str) -> str:
    with open(filename, "w") as f:
        json.dump(plan, f, indent=2)
    return filename
