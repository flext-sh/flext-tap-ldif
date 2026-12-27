# AUTO-GENERATED FILE — Regenerate with: make check
"""Tests.unit package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from tests.unit.test_extract_support import TestsFlextTapLdifExtractSupport


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "TestsFlextTapLdifExtractSupport": ".test_extract_support",
}
__all__ = ("TestsFlextTapLdifExtractSupport",)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
