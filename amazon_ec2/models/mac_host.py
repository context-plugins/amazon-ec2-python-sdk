from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MacHost(SdkBaseModel):
    host_id: Optional[str] = Field(default=UNSET, alias="HostId")
    """The EC2 Mac Dedicated Host ID."""

    mac_os_latest_supported_versions: Optional[list[str]] = Field(default=UNSET, alias="MacOSLatestSupportedVersions")
    """The latest macOS versions that the EC2 Mac Dedicated Host can launch without being upgraded."""


class MacHostDict(TypedDict):
    host_id: NotRequired[str]
    mac_os_latest_supported_versions: NotRequired[list[str]]
