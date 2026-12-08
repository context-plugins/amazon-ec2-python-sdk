from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NitroTpmInfo(SdkBaseModel):
    supported_versions: Optional[list[str]] = Field(default=UNSET, alias="SupportedVersions")
    """Indicates the supported NitroTPM versions."""


class NitroTpmInfoDict(TypedDict):
    supported_versions: NotRequired[list[str]]
