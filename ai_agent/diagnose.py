import json
import os
from datetime import datetime
import requests
from ai_agent.memory import get_best_strategy

OLLAMA_URL = os.getenv("OLLAMA_URL", "http://localhost:11434/api/generate")
MODEL = os.getenv("OLLAMA_MODEL", "qwen2.5:3b")
LOG_FILE = os.path.join("logs", "reasoning.log")


def log_reasoning(message: str) -> None:
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)
    ts = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{ts}] {message}\n")


def build_prompt(anomaly_result: dict, context: dict, evidence=None) -> str:
    anomalies = anomaly_result.get("anomalies", [])
    best_strategy = get_best_strategy(anomalies) if anomalies else None

    strategy_hint = ""
    if best_strategy:
        strategy_hint = (
            f"\nPrevious successful fix:\n"
            f"Action: {best_strategy.get('action', '')}\n"
            f"Target: {best_strategy.get('target', '')}\n"
            f"Prefer this strategy if relevant.\n"
        )

    evidence_block = ""
    if evidence:
        evidence_block = f"\nCollected evidence:\n{json.dumps(evidence, default=str)}\n"

    return (
        "You are an autonomous server recovery AI.\n"
        "Analyze the system telemetry and detected anomalies, then return ONLY a valid JSON object "
        "with keys: root_cause (string), confidence (float 0..1), reasoning (string), "
        "steps (list of objects with 'action' and 'target').\n"
        f"{strategy_hint}"
        f"\nCurrent system status:\n"
        f"CPU: {context.get('cpu', 0)}%\n"
        f"RAM: {context.get('ram', 0)}%\n"
        f"Nginx: {context.get('nginx')}\n"
        f"SSH: {context.get('ssh')}\n"
        f"Database: {context.get('db')}\n"
        f"HTTP: {context.get('http')}\n"
        f"Internet: {context.get('internet')}\n"
        f"\nDetected anomalies: {json.dumps(anomalies)}\n"
        f"{evidence_block}"
    )


def diagnose(anomaly_result: dict, context: dict, evidence=None) -> dict:
    prompt = build_prompt(anomaly_result, context, evidence)
    try:
        resp = requests.post(
            OLLAMA_URL,
            json={
                "model": MODEL,
                "prompt": prompt,
                "stream": False,
            },
            timeout=60,
        )
        resp.raise_for_status()
        raw = resp.json().get("response", "").strip()
        start = raw.find("{")
        end = raw.rfind("}") + 1
        if start != -1 and end > start:
            parsed = json.loads(raw[start:end])
        else:
            raise ValueError("LLM response did not contain valid JSON")
        log_reasoning(f"AI REASONING | {parsed.get('root_cause', 'unknown')} | {parsed.get('reasoning', '')}")
        return parsed
    except Exception as exc:
        log_reasoning(f"AI FALLBACK | {exc}")
        return {
            "root_cause": "fallback",
            "confidence": 0.5,
            "reasoning": str(exc),
            "steps": [
                {
                    "action": "restart_container",
                    "target": "nginx",
                }
            ],
        }
