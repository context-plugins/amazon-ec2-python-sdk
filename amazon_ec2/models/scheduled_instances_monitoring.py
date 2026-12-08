from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScheduledInstancesMonitoring(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Indicates whether monitoring is enabled."""


class ScheduledInstancesMonitoringDict(TypedDict):
    enabled: NotRequired[bool]
