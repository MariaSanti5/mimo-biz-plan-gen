"""
Business Plan Generator Engine — creates comprehensive business plans.
"""
import os
import json
import asyncio
import aiohttp
from typing import Optional

MIMO_API_URL = "https://api.xiaomi.com/v1/chat/completions"
MIMO_MODEL = "MiMo-V2.5"


class BizPlanEngine:
    """AI-powered business plan generator."""

    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv("MIMO_API_KEY", "")

    async def _call_mimo(self, prompt: str) -> str:
        headers = {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}
        payload = {
            "model": MIMO_MODEL,
            "messages": [
                {"role": "system", "content": "You are a senior business consultant. Create detailed, actionable business plans with realistic financial projections."},
                {"role": "user", "content": prompt},
            ],
            "temperature": 0.7,
            "max_tokens": 4000,
        }
        async with aiohttp.ClientSession() as session:
            async with session.post(MIMO_API_URL, json=payload, headers=headers) as resp:
                data = await resp.json()
                return data["choices"][0]["message"]["content"]

    async def generate_plan(self, idea: str, target: str, budget: float) -> dict:
        prompt = (
            f"Create a comprehensive business plan for:\n"
            f"Business Idea: {idea}\nTarget Market: {target}\nInitial Budget: ${budget:,.0f}\n\n"
            f"Provide:\n1. Executive Summary\n2. Company Description\n3. Market Analysis (TAM/SAM/SOM)\n"
            f"4. Competitive Analysis\n5. Products/Services\n6. Marketing Strategy\n"
            f"7. Financial Projections (3-year: revenue, costs, profit, break-even)\n"
            f"8. Team Requirements\n9. Milestones/Roadmap\n"
            f"Format as JSON with keys: executive_summary, company_description, market_analysis, "
            f"competitive_analysis, products_services, marketing_strategy, financial_projections, team, roadmap"
        )
        result = await self._call_mimo(prompt)
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return {"plan": result, "executive_summary": result[:500]}

    async def generate_swot(self, idea: str, industry: str) -> dict:
        prompt = (
            f"Create a detailed SWOT analysis for a {industry} business: {idea}\n"
            f"Provide at least 5 items for each category.\n"
            f"Format as JSON with keys: strengths, weaknesses, opportunities, threats (arrays)"
        )
        result = await self._call_mimo(prompt)
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return {"swot": result}

    async def generate_financials(self, idea: str, budget: float, years: int = 3) -> dict:
        prompt = (
            f"Create {years}-year financial projections for: {idea}\nInitial budget: ${budget:,.0f}\n"
            f"Provide monthly Year 1, quarterly Year 2-3.\n"
            f"Include: revenue, COGS, operating expenses, net profit, cash flow.\n"
            f"Format as JSON with keys: year1 (monthly), year2 (quarterly), year3 (quarterly), assumptions"
        )
        result = await self._call_mimo(prompt)
        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return {"financials": result}

    async def process(self, data: dict) -> dict:
        mode = data.get("mode", "plan")
        idea = data.get("idea", "")
        budget = float(data.get("budget", 50000))
        if mode == "plan":
            r = await self.generate_plan(idea, data.get("target", ""), budget)
            return {**r, "status": "success"}
        elif mode == "swot":
            r = await self.generate_swot(idea, data.get("industry", ""))
            return {**r, "status": "success"}
        elif mode == "financials":
            r = await self.generate_financials(idea, budget)
            return {**r, "status": "success"}
        return {"error": "Invalid mode", "status": "error"}
