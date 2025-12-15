from typing import Optional, Dict
import logging

logger = logging.getLogger(__name__)


def get_ai_suggestions(
    *,
    context: Dict,
    timeout_seconds: int = 5,
) -> Optional[Dict]:
    """
    Returns AI-generated suggestions if available.

    This function is advisory only.
    On any failure, returns None.
    """

    try:
        # Placeholder for actual AI call integration
        # This should be replaced with a real client later
        # while keeping this interface unchanged.

        # Example expected response shape (advisory):
        # {
        #   "substitutions": {...},
        #   "notes": "seasonal preference"
        # }

        # For now, AI is disabled safely.
        logger.info("AI suggestions skipped (guarded mode).")
        return None

    except Exception as exc:
        logger.warning(f"AI suggestion failed safely: {exc}")
        return None
