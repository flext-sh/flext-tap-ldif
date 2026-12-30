"""The LDIF tap runs the standard tests of the Singer SDK on a real file.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from pathlib import Path

from flext_meltano import FlextMeltanoSingerTesting

from tests import FlextTapLdifExtractService, u


class TestsFlextTapLdifCertification(
    FlextMeltanoSingerTesting.tap_tests(
        u.TapLdif.tap_spec(),
        FlextTapLdifExtractService(),
        {"file_path": str(Path(__file__).parents[1] / "fixtures" / "people.ldif")},
    )
):
    """Collect the native Singer certification through the module's test class."""
