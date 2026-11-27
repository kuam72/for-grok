"""Which large model to use: provider presets and the saved settings."""

from __future__ import annotations

import json
import os
from pathlib import Path

# Every provider here speaks the OpenAI-compatible chat API.
PROVIDERS = {
    "deepseek": {"name": "DeepSeek", "base_url": "https://api.deepseek.com", "model": "deepseek-chat"},
    "qwen": {"name": "通义千问（阿里云百炼）", "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1", "model": "qwen-plus"},
    "zhipu": {"name": "智谱 GLM", "base_url": "https://open.bigmodel.cn/api/paas/v4", "model": "glm-4-plus"},
    "moonshot": {"name": "Kimi（月之暗面）", "base_url": "https://api.moonshot.cn/v1", "model": "moonshot-v1-32k"},
    "doubao": {"name": "豆包（火山方舟）", "base_url": "https://ark.cn-beijing.volces.com/api/v3", "model": ""},
    "openai": {"name": "OpenAI", "base_url": "https://api.openai.com/v1", "model": "gpt-4o"},
    "ollama": {"name": "Ollama（本机运行，免费，无需密钥）", "base_url": "http://localhost:11434/v1", "model": "qwen2.5"},
    "custom": {"name": "自定义（任何 OpenAI 兼容接口）", "base_url": "", "model": ""},
}


def config_path() -> Path:
    if os.environ.get("FANYI_CONFIG"):
        return Path(os.environ["FANYI_CONFIG"])
    base = os.environ.get("APPDATA") or os.environ.get("XDG_CONFIG_HOME") or str(Path.home() / ".config")
    return Path(base) / "fanyi" / "config.json"


def load() -> dict:
    try:
        return json.loads(config_path().read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def save(cfg: dict) -> None:
    p = config_path()
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(cfg, ensure_ascii=False, indent=2), encoding="utf-8")
    try:
        p.chmod(0o600)  # the file holds the API key
    except OSError:
        pass


REALTIME_DEFAULT_MODEL = {"openai": "gpt-realtime", "qwen": "qwen3-omni-flash-realtime"}


def _realtime(cfg: dict) -> dict:
    """Phone-call mode: OpenAI Realtime or Qwen-Omni-Realtime (speech-to-speech)."""
    env = os.environ.get
    prov = env("FANYI_REALTIME_PROVIDER") or cfg.get("realtime_provider") or (
        "qwen" if cfg.get("provider") == "qwen" else "openai")
    main_p = "qwen" if cfg.get("provider") == "qwen" else cfg.get("provider")
    return {
        "realtime_provider": prov,
        "realtime_api_key": env("FANYI_REALTIME_API_KEY") or cfg.get("realtime_api_key")
        or (cfg.get("api_key", "") if main_p == prov else ""),
        "realtime_model": env("FANYI_REALTIME_MODEL") or cfg.get("realtime_model") or REALTIME_DEFAULT_MODEL.get(prov, ""),
        "realtime_base_url": env("FANYI_REALTIME_BASE_URL") or cfg.get("realtime_base_url") or "https://api.openai.com/v1",
        "realtime_ws_url": env("FANYI_REALTIME_WS_URL") or cfg.get("realtime_ws_url")
        or "wss://dashscope.aliyuncs.com/api-ws/v1/realtime",
        "realtime_voice": cfg.get("realtime_voice") or "marin",
    }


def resolve(model: str = "") -> dict:
    """Settings in effect: environment variables win over the saved file."""
    cfg = load()
    preset = PROVIDERS.get(cfg.get("provider", ""), {})
    return {
        "provider": cfg.get("provider", ""),
        "base_url": os.environ.get("FANYI_BASE_URL") or cfg.get("base_url") or preset.get("base_url", ""),
        "api_key": os.environ.get("FANYI_API_KEY") or cfg.get("api_key", ""),
        "model": model or os.environ.get("FANYI_MODEL") or cfg.get("model") or preset.get("model", ""),
        # Cloud speech recognition: an OpenAI-compatible transcription model such
        # as whisper-1. Empty means recognise speech on this computer instead.
        "speech_model": os.environ.get("FANYI_SPEECH_MODEL") or cfg.get("speech_model", ""),
        "speech_base_url": os.environ.get("FANYI_SPEECH_BASE_URL") or cfg.get("speech_base_url", ""),
        # Vision: the model that looks at pictures. Falls back to the main model.
        "vision_model": os.environ.get("FANYI_VISION_MODEL") or cfg.get("vision_model", ""),
        "vision_base_url": os.environ.get("FANYI_VISION_BASE_URL") or cfg.get("vision_base_url", ""),
        "vision_api_key": os.environ.get("FANYI_VISION_API_KEY") or cfg.get("vision_api_key", ""),
        # Phone-call mode uses OpenAI's Realtime (speech-to-speech) API.
        **_realtime(cfg),
        "speech_api_key": os.environ.get("FANYI_SPEECH_API_KEY") or cfg.get("speech_api_key", ""),
    }
