# scripts/seed_models.py
import asyncio
from database import models_collection, init_indexes
from models.llm_model import LLMModel

SEED = [
    LLMModel(name="qwen2.5:3b", provider="ollama", tier="strong",
             parameter_count_b=3.0, context_window=32768,
             supports_json=True, max_complexity=4),
    LLMModel(name="llama3.2:1b", provider="ollama", tier="cheap",
             parameter_count_b=1.0, context_window=131072,
             supports_json=False, max_complexity=2,
             escalates_to="qwen2.5:3b"),
]

async def main():
    await init_indexes()
    for m in SEED:
        doc = m.model_dump()
        created_at = doc.pop("created_at")
        await models_collection.update_one(
            {"name": m.name},
            {"$set": doc, "$setOnInsert": {"created_at": created_at}},
            upsert=True,
        )

asyncio.run(main())