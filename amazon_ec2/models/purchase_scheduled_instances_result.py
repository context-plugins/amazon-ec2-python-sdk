from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_instance import ScheduledInstance, ScheduledInstanceDict


class PurchaseScheduledInstancesResult(SdkBaseModel):
    scheduled_instance_set: Optional[list[ScheduledInstance]] = Field(default=UNSET, alias="ScheduledInstanceSet")
    """Information about the Scheduled Instances."""


class PurchaseScheduledInstancesResultDict(TypedDict):
    scheduled_instance_set: NotRequired[list[ScheduledInstanceDict]]
