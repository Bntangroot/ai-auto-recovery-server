from typing import Dict, List
from datetime import datetime


def now() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def create_diagnosis(
    experiment_id: str,
    fault_type: str,
    root_cause: str,
    confidence: float,
    reasoning: str,
    steps: List[Dict],
    evidence: List[str],
    severity: str = "UNKNOWN",
    recommended_action: str = "",
    model: str = "",
    raw_response: str = "",
    diagnosis_time: float = 0.0
) -> Dict:

    return {

        "experiment_id": experiment_id,

        "fault_type": fault_type,

        "timestamp": now(),

        "root_cause": root_cause,

        "severity": severity,

        "confidence": confidence,

        "reasoning": reasoning,

        "evidence": evidence,

        "recommended_action": recommended_action,

        "steps": steps,

        "llm_model": model,

        "raw_response": raw_response,

        "diagnosis_time": diagnosis_time

    }


def create_action_result(
    experiment_id: str,
    action: str,
    target: str,
    success: bool,
    execution_time: float,
    output: str = ""
) -> Dict:

    return {

        "experiment_id": experiment_id,

        "timestamp": now(),

        "action": action,

        "target": target,

        "success": success,

        "execution_time": execution_time,

        "output": output

    }


def create_validation_result(
    experiment_id: str,
    status: str,
    http_status: int,
    latency: float,
    details: str = ""
) -> Dict:

    return {

        "experiment_id": experiment_id,

        "timestamp": now(),

        "status": status,

        "http_status": http_status,

        "latency": latency,

        "details": details

    }


def create_rollback_result(
    experiment_id: str,
    rollback_used: bool,
    checkpoint: str,
    reason: str,
    rollback_time: float
) -> Dict:

    return {

        "experiment_id": experiment_id,

        "timestamp": now(),

        "rollback_used": rollback_used,

        "checkpoint": checkpoint,

        "reason": reason,

        "rollback_time": rollback_time

    }


def create_summary(
    experiment_id: str,
    fault_type: str,
    root_cause: str,
    confidence: float,
    action: str,
    target: str,
    validation: str,
    rollback: bool,
    recovery_success: bool,
    recovery_time: float
) -> Dict:

    return {

        "experiment_id": experiment_id,

        "fault_type": fault_type,

        "timestamp": now(),

        "root_cause": root_cause,

        "confidence": confidence,

        "action": action,

        "target": target,

        "validation": validation,

        "rollback": rollback,

        "recovery_success": recovery_success,

        "recovery_time": recovery_time

    }


def create_metrics(
    experiment_id: str,
    cpu: float,
    ram: float,
    disk: float,
    latency: float,
    nginx: bool,
    ssh: bool,
    db: bool,
    internet: bool
) -> Dict:

    return {

        "experiment_id": experiment_id,

        "timestamp": now(),

        "cpu": cpu,

        "ram": ram,

        "disk": disk,

        "latency": latency,

        "nginx": nginx,

        "ssh": ssh,

        "db": db,

        "internet": internet

    }
