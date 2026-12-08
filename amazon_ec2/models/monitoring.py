from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_monitoring import StateMonitoringOrStr


class Monitoring(SdkBaseModel):
    state: Optional[StateMonitoringOrStr] = Field(default=UNSET, alias="State")
    """Indicates whether detailed monitoring is enabled. Otherwise, basic monitoring is enabled."""


class MonitoringDict(TypedDict):
    state: NotRequired[StateMonitoringOrStr]
