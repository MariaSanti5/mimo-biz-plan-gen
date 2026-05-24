"""Demo for mimo-biz-plan-gen."""
import asyncio, sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from core.engine import BizPlanEngine

async def main():
    engine = BizPlanEngine()
    print("📊 Business Plan Generator Demo\n")
    result = await engine.generate_plan("AI-powered fitness app", "Health-conscious millennials", 100000)
    print("Result:", result)

if __name__ == "__main__":
    asyncio.run(main())
