from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_manager_monitored_tag_key import CapacityManagerMonitoredTagKey, CapacityManagerMonitoredTagKeyDict


class GetCapacityManagerMonitoredTagKeysResult(SdkBaseModel):
    capacity_manager_tag_keys: Optional[list[CapacityManagerMonitoredTagKey]] = Field(
        default=UNSET, alias="CapacityManagerTagKeys"
    )
    """The list of tag keys being monitored by Capacity Manager, including their current status and metadata."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetCapacityManagerMonitoredTagKeysResultDict(TypedDict):
    capacity_manager_tag_keys: NotRequired[list[CapacityManagerMonitoredTagKeyDict]]
    next_token: NotRequired[str]
