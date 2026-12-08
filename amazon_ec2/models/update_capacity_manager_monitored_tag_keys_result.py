from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_manager_monitored_tag_key import CapacityManagerMonitoredTagKey, CapacityManagerMonitoredTagKeyDict


class UpdateCapacityManagerMonitoredTagKeysResult(SdkBaseModel):
    capacity_manager_tag_keys: Optional[list[CapacityManagerMonitoredTagKey]] = Field(
        default=UNSET, alias="CapacityManagerTagKeys"
    )
    """The list of tag keys affected by the update, including their current status and metadata."""


class UpdateCapacityManagerMonitoredTagKeysResultDict(TypedDict):
    capacity_manager_tag_keys: NotRequired[list[CapacityManagerMonitoredTagKeyDict]]
