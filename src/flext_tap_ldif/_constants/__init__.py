# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Tap Ldif. Constants package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_tap_ldif._constants.base import FlextTapLdifConstantsBase
    from flext_tap_ldif._constants.values import FlextTapLdifConstantsValues


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTapLdifConstantsBase": ".base",
    "FlextTapLdifConstantsValues": ".values",
}
__all__ = ("FlextTapLdifConstantsBase", "FlextTapLdifConstantsValues")

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
