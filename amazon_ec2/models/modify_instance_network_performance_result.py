from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.bandwidth_weighting_modify_instance_network_performance_result import (
    BandwidthWeightingModifyInstanceNetworkPerformanceResultOrStr,
)


class ModifyInstanceNetworkPerformanceResult(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The instance ID that was updated."""

    bandwidth_weighting: Optional[BandwidthWeightingModifyInstanceNetworkPerformanceResultOrStr] = Field(
        default=UNSET, alias="BandwidthWeighting"
    )
    """Contains the updated configuration for bandwidth weighting on the specified instance."""


class ModifyInstanceNetworkPerformanceResultDict(TypedDict):
    instance_id: NotRequired[str]
    bandwidth_weighting: NotRequired[BandwidthWeightingModifyInstanceNetworkPerformanceResultOrStr]
