from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchTemplatesMonitoringRequest(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Specify true to enable detailed monitoring. Otherwise, basic monitoring is enabled."""


class LaunchTemplatesMonitoringRequestDict(TypedDict):
    enabled: NotRequired[bool]
