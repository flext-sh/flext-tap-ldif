"""Settings for FLEXT Tap LDIF — namespaced under ``settings.TapLdif``.

Universal fields via MRO; project fields in the ``TapLdif`` group with simple
scalar types (env-settable). Path derivation lives in consumers, not settings.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from pydantic_settings import SettingsConfigDict

from typing import TYPE_CHECKING, Annotated, ClassVar

from flext_core import u, FlextSettings, m, t


class FlextTapLdifSettings(FlextSettings):
    """Tap-LDIF runtime settings; fields under ``settings.TapLdif.*``."""

    model_config: ClassVar[t.SettingsConfigDict] = SettingsConfigDict(
        env_prefix="FLEXT_TAP_LDIF_",
        env_nested_delimiter="__",
        extra="ignore",
        validate_assignment=True,
    )

    class _TapLdif(m.StrictModel):
        """Namespaced tap-LDIF settings."""

        file_path: Annotated[str | None, m.Field(description="LDIF file path")] = None
        directory_path: Annotated[
            str | None, m.Field(description="LDIF directory path")
        ] = None
        file_pattern: Annotated[str, m.Field(description="LDIF file glob pattern")] = (
            "*.ldif"
        )
        encoding: Annotated[str, m.Field(description="File encoding")] = "utf-8"
        strict_parsing: Annotated[bool, m.Field(description="Strict LDIF parsing")] = (
            True
        )
        max_file_size_mb: Annotated[
            int, m.Field(ge=1, description="Max file size (MB)")
        ] = 100

    if TYPE_CHECKING:
        TapLdif: _TapLdif
    else:
        TapLdif: _TapLdif = m.Field(
            default_factory=_TapLdif,
            description="Namespaced tap-LDIF settings.",
        )


settings: FlextTapLdifSettings = FlextTapLdifSettings.fetch_global()
"""Pre-instantiated settings singleton — ``from flext_tap_ldif import settings``."""

__all__: list[str] = ["FlextTapLdifSettings", "settings"]
