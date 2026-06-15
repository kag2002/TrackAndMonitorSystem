from __future__ import annotations

import os
from typing import Any

from langfuse import observe, get_client

class _LangfuseContextWrapper:
    def __init__(self):
        self._client = get_client()

    def update_current_trace(self, **kwargs: Any) -> None:
        self._client.update_current_trace(**kwargs)

    def update_current_observation(self, **kwargs: Any) -> None:
        # Try updating generation first, fall back to span
        try:
            self._client.update_current_generation(**kwargs)
        except Exception:
            try:
                self._client.update_current_span(**kwargs)
            except Exception:
                pass

langfuse_context = _LangfuseContextWrapper()


def tracing_enabled() -> bool:
    return bool(os.getenv("LANGFUSE_PUBLIC_KEY") and os.getenv("LANGFUSE_SECRET_KEY"))
