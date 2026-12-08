from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_monitoring import InstanceMonitoring, InstanceMonitoringDict


class UnmonitorInstancesResult(SdkBaseModel):
    instance_monitorings: Optional[list[InstanceMonitoring]] = Field(default=UNSET, alias="InstanceMonitorings")
    """The monitoring information."""


class UnmonitorInstancesResultDict(TypedDict):
    instance_monitorings: NotRequired[list[InstanceMonitoringDict]]
