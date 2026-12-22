import os
import json

from monitoring.logger import log_summary


def build_summary(
    experiment,
    diagnosis,
    action_result,
    validation_result,
    rollback_result
):

    summary = {

        "experiment_id":
            experiment["experiment_id"],

        "fault_type":
            experiment["fault_type"],

        "root_cause":
            diagnosis.get(
                "root_cause"
            ),

        "severity":
            diagnosis.get(
                "severity"
            ),

        "confidence":
            diagnosis.get(
                "confidence"
            ),

        "recommended_action":
            diagnosis.get(
                "recommended_action"
            ),

        "validation":
            validation_result.get(
                "status"
            ),

        "rollback":
            rollback_result.get(
                "rollback_used"
            ),

        "recovery_success":

            validation_result.get(
                "recovered"
            ),

        "execution_time":

            action_result.get(
                "execution_time"
            ),

        "rollback_time":

            rollback_result.get(
                "rollback_time"
            )

    }

    log_summary(
        experiment,
        summary
    )

    return summary
