from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_instance_event_window_api import (
    StateAmazonElasticComputeCloudInstanceEventWindowApiOrStr,
)


class InstanceEventWindowStateChange(SdkBaseModel):
    instance_event_window_id: Optional[str] = Field(default=UNSET, alias="InstanceEventWindowId")
    """The ID of the event window."""

    state: Optional[StateAmazonElasticComputeCloudInstanceEventWindowApiOrStr] = Field(default=UNSET, alias="State")
    """The current state of the event window."""


class InstanceEventWindowStateChangeDict(TypedDict):
    instance_event_window_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudInstanceEventWindowApiOrStr]
