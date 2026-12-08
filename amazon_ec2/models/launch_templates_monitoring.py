from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchTemplatesMonitoring(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether detailed monitoring is enabled. Otherwise, basic monitoring is enabled."""


class LaunchTemplatesMonitoringDict(TypedDict):
    enabled: NotRequired[bool]
