from __future__ import annotations

import os

import httpx


class LLMError(RuntimeError):
    pass


def _config() -> tuple[str, str, str]:
    return (
        os.getenv("LLM_BASE_URL", "").rstrip("/"),
        os.getenv("LLM_API_KEY", ""),
        os.getenv("LLM_MODEL", ""),
    )


def is_configured() -> bool:
    base_url, api_key, model = _config()
    return bool(base_url and api_key and model)


async def chat(messages: list[dict[str, str]], timeout: float = 60.0) -> str:
    base_url, api_key, model = _config()
    if not is_configured():
        raise LLMError("LLM 未配置")

    payload = {"model": model, "messages": messages, "temperature": 0.3}
    headers = {"Authorization": f"Bearer {api_key}"}

    async with httpx.AsyncClient(timeout=timeout) as client:
        response = await client.post(
            f"{base_url}/chat/completions", json=payload, headers=headers
        )
        response.raise_for_status()
        data = response.json()

    try:
        return data["choices"][0]["message"]["content"]
    except (KeyError, IndexError) as exc:
        raise LLMError("模型返回格式异常") from exc
