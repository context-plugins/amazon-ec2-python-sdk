from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .monitoring import Monitoring, MonitoringDict


class InstanceMonitoring(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    monitoring: Optional[Monitoring] = Field(default=UNSET, alias="Monitoring")


class InstanceMonitoringDict(TypedDict):
    instance_id: NotRequired[str]
    monitoring: NotRequired[MonitoringDict]
