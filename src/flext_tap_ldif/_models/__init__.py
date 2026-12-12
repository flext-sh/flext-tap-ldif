# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Tap Ldif. Models package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_tap_ldif._models.base import FlextTapLdifModelsBase
    from flext_tap_ldif._models.config import FlextTapLdifModelsConfig


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTapLdifModelsBase": ".base",
    "FlextTapLdifModelsConfig": ".config",
}
__all__ = ("FlextTapLdifModelsBase", "FlextTapLdifModelsConfig")

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
