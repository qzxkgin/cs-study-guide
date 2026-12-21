from __future__ import annotations

from fastapi import APIRouter, HTTPException

from app.schemas import ChatRequest
from app.services import llm

router = APIRouter(tags=["chat"])


@router.post("/chat")
async def chat(payload: ChatRequest) -> dict:
    if not llm.is_configured():
        return {
            "configured": False,
            "reply": "模型尚未配置。请在 backend/.env 中设置 LLM_BASE_URL、LLM_API_KEY、LLM_MODEL 后重启服务。当前仍可使用规则推荐。",
        }
    try:
        reply = await llm.chat([message.model_dump() for message in payload.messages])
    except llm.LLMError as exc:
        raise HTTPException(status_code=502, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=502, detail=f"模型调用失败：{exc}") from exc
    return {"configured": True, "reply": reply}
