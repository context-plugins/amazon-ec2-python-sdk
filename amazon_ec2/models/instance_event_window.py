from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_instance_event_window_api import (
    StateAmazonElasticComputeCloudInstanceEventWindowApiOrStr,
)
from .instance_event_window_association_target import (
    InstanceEventWindowAssociationTarget,
    InstanceEventWindowAssociationTargetDict,
)
from .instance_event_window_time_range import InstanceEventWindowTimeRange, InstanceEventWindowTimeRangeDict
from .tag_model import TagModel, TagModelDict


class InstanceEventWindow(SdkBaseModel):
    instance_event_window_id: Optional[str] = Field(default=UNSET, alias="InstanceEventWindowId")
    """The ID of the event window."""

    time_ranges: Optional[list[InstanceEventWindowTimeRange]] = Field(default=UNSET, alias="TimeRanges")
    """One or more time ranges defined for the event window."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the event window."""

    cron_expression: Optional[str] = Field(default=UNSET, alias="CronExpression")
    """The cron expression defined for the event window."""

    association_target: Optional[InstanceEventWindowAssociationTarget] = Field(default=UNSET, alias="AssociationTarget")
    state: Optional[StateAmazonElasticComputeCloudInstanceEventWindowApiOrStr] = Field(default=UNSET, alias="State")
    """The current state of the event window."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The instance tags associated with the event window."""


class InstanceEventWindowDict(TypedDict):
    instance_event_window_id: NotRequired[str]
    time_ranges: NotRequired[list[InstanceEventWindowTimeRangeDict]]
    name: NotRequired[str]
    cron_expression: NotRequired[str]
    association_target: NotRequired[InstanceEventWindowAssociationTargetDict]
    state: NotRequired[StateAmazonElasticComputeCloudInstanceEventWindowApiOrStr]
    tags: NotRequired[list[TagModelDict]]
