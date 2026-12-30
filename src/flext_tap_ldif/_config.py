"""FlextTapLdifConfig — frozen config singleton for flext-tap-ldif (ADR-005 §7).

Business-rule SSOT: the stream contracts (name, Singer schema, primary keys)
live in the packaged ``flext_tap_ldif/config/tap-ldif.yaml`` under the ``TapLdif:``
key and are exposed through the ``config.TapLdif`` JSON document.
The ``u.TapLdif.tap_ldif()`` reader validates the stream entries through Core
EntryCatalog (ADR-043). Each stream ID, ordered primary keys and JSON object
schema pass to the Singer tap spec. Config keeps its layer direction
(ADR-005 §2).
Config holds the business rules; ``settings`` holds the adjustable runtime
parameters (``.env`` / env vars / local settings / CLI).

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from typing import Annotated

from flext_core import t
from flext_meltano import FlextMeltanoConfig, m


class FlextTapLdifConfig(FlextMeltanoConfig):
    """TapLdif config auto-loaded from ``config/*.yaml``.

    ``FlextMeltanoConfig`` already carries ``FlextSettings`` first (ENFORCE-042),
    so the class stays a frozen, YAML-validated config singleton. The YAML
    ``TapLdif:`` slice is exposed as JSON; the typed validated
    view lives behind ``u.TapLdif.tap_ldif()``.
    """

    TapLdif: Annotated[
        t.JsonMapping,
        m.Field(
            description="Packaged Entry catalog document for TapLdif.",
        ),
    ] = m.Field(default_factory=dict)


config: FlextTapLdifConfig
"The process-wide frozen config singleton; resolved on first read."


def __getattr__(name: str) -> FlextTapLdifConfig:
    """Resolve the config singleton only when it is read.

    Returns:
        The validated process-wide singleton.

    Raises:
        AttributeError: For any other name.

    """
    if name == "config":
        return FlextTapLdifConfig.fetch_global()
    raise AttributeError(name)


__all__: list[str] = ["FlextTapLdifConfig", "config"]
