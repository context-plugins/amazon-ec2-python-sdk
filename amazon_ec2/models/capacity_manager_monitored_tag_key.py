from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_capacity_manager_monitored_tag_key import StatusCapacityManagerMonitoredTagKeyOrStr


class CapacityManagerMonitoredTagKey(SdkBaseModel):
    tag_key: Optional[str] = Field(default=UNSET, alias="TagKey")
    """The tag key being monitored."""

    status: Optional[StatusCapacityManagerMonitoredTagKeyOrStr] = Field(default=UNSET, alias="Status")
    """The current status of the monitored tag key. Valid values are activating, activated, deactivating, and
    suspended."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """A message providing additional details about the current status of the monitored tag key."""

    capacity_manager_provided: Optional[bool] = Field(default=UNSET, alias="CapacityManagerProvided")
    """Indicates whether this tag key is provided by Capacity Manager by default, rather than being user-activated."""

    earliest_datapoint_timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EarliestDatapointTimestamp")
    """The earliest timestamp from which tag data is available for queries, in UTC ISO 8601 format."""


class CapacityManagerMonitoredTagKeyDict(TypedDict):
    tag_key: NotRequired[str]
    status: NotRequired[StatusCapacityManagerMonitoredTagKeyOrStr]
    status_message: NotRequired[str]
    capacity_manager_provided: NotRequired[bool]
    earliest_datapoint_timestamp: NotRequired[RFC3339DateTime]
