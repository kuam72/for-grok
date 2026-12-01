"""Keys and routing: which provider and model does each job.

The user saves one key per provider. Four jobs are then assigned automatically
to the providers whose keys are present:

    text      the brain: translates, writes code, answers
    vision    the eyes: reads pictures
    speech    the ears: turns speech into text
    realtime  phone-call mode: speech in, speech out

A job can also be pinned to a provider, and its model name overridden.
"""

from __future__ import annotations

import json
import os
from pathlib import Path

ROLES = ("text", "vision", "speech", "realtime", "image")

# Every provider here speaks the OpenAI-compatible chat API. A provider can do a
# job only if it lists a model for it. Model names are defaults and can go out
# of date; the settings page lets the user change them.
PROVIDERS = {
    "qwen": {"name": "通义千问（阿里云百炼）", "site": "https://bailian.console.aliyun.com/", "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1",
             "text": "qwen-plus", "vision": "qwen-vl-max", "realtime": "qwen3-omni-flash-realtime", "image": "wanx2.1-t2i-turbo"},
    "deepseek": {"name": "DeepSeek", "site": "https://platform.deepseek.com/api_keys", "base_url": "https://api.deepseek.com", "text": "deepseek-chat"},
    "zhipu": {"name": "智谱 GLM", "site": "https://open.bigmodel.cn/usercenter/apikeys", "base_url": "https://open.bigmodel.cn/api/paas/v4",
              "text": "glm-4-plus", "vision": "glm-4v-plus", "image": "cogview-3-flash"},
    "moonshot": {"name": "Kimi（月之暗面）", "site": "https://platform.moonshot.cn/console/api-keys", "base_url": "https://api.moonshot.cn/v1",
                 "text": "moonshot-v1-32k", "vision": "moonshot-v1-32k-vision-preview"},
    "siliconflow": {"name": "硅基流动 SiliconFlow", "site": "https://cloud.siliconflow.cn/account/ak", "base_url": "https://api.siliconflow.cn/v1",
                    "text": "deepseek-ai/DeepSeek-V3", "vision": "Qwen/Qwen2.5-VL-72B-Instruct",
                    "speech": "FunAudioLLM/SenseVoiceSmall", "image": "Kwai-Kolors/Kolors"},
    "openai": {"name": "OpenAI", "site": "https://platform.openai.com/api-keys", "base_url": "https://api.openai.com/v1",
               "text": "gpt-4o", "vision": "gpt-4o", "speech": "whisper-1", "realtime": "gpt-realtime", "image": "gpt-image-2"},
    "doubao": {"name": "豆包（火山方舟，模型名需填接入点 ID）", "site": "https://console.volcengine.com/ark", "base_url": "https://ark.cn-beijing.volces.com/api/v3",
               "text": "", "image": "doubao-seedream-5-0-flash-260915"},
    # Voice calls only. Its own credentials (speech console), not the Ark key above; the "model" is the model version.
    "doubao_voice": {"name": "豆包实时语音（填 App ID 和 Access Token，中间用空格隔开）", "site": "https://console.volcengine.com/speech/app", "base_url": "",
                     "realtime": "1.2.1.1", "pair": True},
    "ollama": {"name": "Ollama（本机运行，免费，无需密钥）", "base_url": "http://localhost:11434/v1",
               "text": "qwen2.5", "vision": "llava", "no_key": True},
    "custom": {"name": "自定义（任何 OpenAI 兼容接口）", "base_url": "", "text": "", "vision": "", "speech": ""},
}
for _p in PROVIDERS.values():
    _p["model"] = _p.get("text", "")  # older name for the text model

# Who gets a job when several saved keys could do it.
ORDER = {
    "text": ["qwen", "deepseek", "openai", "zhipu", "moonshot", "siliconflow", "doubao"],
    "vision": ["qwen", "openai", "zhipu", "moonshot", "siliconflow"],
    "speech": ["openai", "siliconflow"],
    "realtime": ["qwen", "openai", "doubao_voice"],
    "image": ["qwen", "zhipu", "siliconflow", "openai", "doubao"],
}
REALTIME_DEFAULT_MODEL = {"openai": "gpt-realtime", "qwen": "qwen3-omni-flash-realtime", "doubao_voice": "1.2.1.1"}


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
        p.chmod(0o600)  # the file holds API keys
    except OSError:
        pass


def saved_keys(cfg: dict) -> dict:
    """Keys by provider, including ones saved by older versions of the settings."""
    keys = {k: v for k, v in (cfg.get("keys") or {}).items() if v}
    if cfg.get("api_key") and cfg.get("provider"):
        keys.setdefault(cfg["provider"], cfg["api_key"])
    if cfg.get("realtime_api_key"):
        keys.setdefault(cfg.get("realtime_provider") or "openai", cfg["realtime_api_key"])
    return keys


def base_url_of(provider: str, cfg: dict) -> str:
    if provider in ("custom", "ollama") or provider == cfg.get("provider"):
        return (cfg.get("urls") or {}).get(provider) or (
            cfg.get("base_url") if provider == cfg.get("provider") else "") or PROVIDERS.get(provider, {}).get("base_url", "")
    return (cfg.get("urls") or {}).get(provider) or PROVIDERS.get(provider, {}).get("base_url", "")


def assign(role: str, cfg: dict) -> dict:
    """The provider, model, address and key that do `role`; empty provider if none can."""
    keys = saved_keys(cfg)
    pinned = (cfg.get("route") or {}).get(role, "")
    if not pinned and role == "text":
        pinned = cfg.get("provider", "")  # the single provider of older settings

    def usable(p: str) -> bool:
        info = PROVIDERS.get(p)
        return bool(info) and role in info and (bool(keys.get(p)) or info.get("no_key") or p == "custom")

    provider = pinned if pinned and usable(pinned) else next((p for p in ORDER[role] if usable(p)), "")
    if not provider:
        return {"provider": "", "model": "", "base_url": "", "api_key": ""}
    model = (cfg.get("models") or {}).get(role) or PROVIDERS[provider].get(role, "")
    if role == "text" and not (cfg.get("models") or {}).get("text") and provider == cfg.get("provider"):
        model = cfg.get("model") or model
    return {"provider": provider, "model": model, "base_url": base_url_of(provider, cfg), "api_key": keys.get(provider, "")}


def migrate(cfg: dict) -> dict:
    """Move settings saved by older versions into the keys / route / models layout."""
    keys = saved_keys(cfg)
    old = cfg.get("provider", "")
    if old:
        cfg.setdefault("route", {}).setdefault("text", old)
        if cfg.get("model") and cfg["model"] != PROVIDERS.get(old, {}).get("text"):
            cfg.setdefault("models", {}).setdefault("text", cfg["model"])
        if cfg.get("base_url") and cfg["base_url"] != PROVIDERS.get(old, {}).get("base_url"):
            cfg.setdefault("urls", {}).setdefault(old, cfg["base_url"])
    if cfg.get("realtime_model"):
        cfg.setdefault("models", {}).setdefault("realtime", cfg["realtime_model"])
    cfg["keys"] = keys
    for k in ("provider", "api_key", "base_url", "model", "realtime_api_key", "realtime_provider", "realtime_model"):
        cfg.pop(k, None)
    return cfg


def routes(cfg: dict | None = None) -> dict:
    cfg = load() if cfg is None else cfg
    return {role: assign(role, cfg) for role in ROLES}


def resolve(model: str = "") -> dict:
    """Settings in effect. Environment variables win over the saved file."""
    cfg = load()
    env = os.environ.get
    r = routes(cfg)
    text, vision, speech, rt = r["text"], r["vision"], r["speech"], r["realtime"]

    # Older settings stored these per job; they still win when present.
    vision_model = env("FANYI_VISION_MODEL") or cfg.get("vision_model") or vision["model"]
    speech_model = env("FANYI_SPEECH_MODEL") or cfg.get("speech_model") or speech["model"]
    rt_provider = env("FANYI_REALTIME_PROVIDER") or rt["provider"] or cfg.get("realtime_provider") or "openai"
    rt_key = env("FANYI_REALTIME_API_KEY") or (rt["api_key"] if rt["provider"] == rt_provider else "") \
        or saved_keys(cfg).get(rt_provider, "")
    return {
        "provider": text["provider"],
        "base_url": env("FANYI_BASE_URL") or text["base_url"],
        "api_key": env("FANYI_API_KEY") or text["api_key"],
        "model": model or env("FANYI_MODEL") or text["model"],
        "vision_model": vision_model,
        "vision_base_url": env("FANYI_VISION_BASE_URL") or cfg.get("vision_base_url") or vision["base_url"],
        "vision_api_key": env("FANYI_VISION_API_KEY") or cfg.get("vision_api_key") or vision["api_key"],
        # Empty speech model: recognise speech on this computer instead of in the cloud.
        "speech_model": speech_model,
        "speech_base_url": env("FANYI_SPEECH_BASE_URL") or cfg.get("speech_base_url") or speech["base_url"],
        "speech_api_key": env("FANYI_SPEECH_API_KEY") or cfg.get("speech_api_key") or speech["api_key"],
        "realtime_provider": rt_provider,
        "realtime_api_key": rt_key,
        "realtime_model": env("FANYI_REALTIME_MODEL") or (cfg.get("models") or {}).get("realtime")
        or cfg.get("realtime_model") or REALTIME_DEFAULT_MODEL.get(rt_provider, ""),
        "realtime_base_url": env("FANYI_REALTIME_BASE_URL") or cfg.get("realtime_base_url") or "https://api.openai.com/v1",
        "realtime_ws_url": env("FANYI_REALTIME_WS_URL") or cfg.get("realtime_ws_url")
        or "wss://dashscope.aliyuncs.com/api-ws/v1/realtime",
        "realtime_voice": cfg.get("realtime_voice") or "marin",
        "doubao_ws_url": env("FANYI_DOUBAO_WS_URL") or "",     # only the tests point this elsewhere
    }
