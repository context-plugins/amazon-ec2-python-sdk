from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.bandwidth_weighting_instance_network_performance_options_request import (
    BandwidthWeightingInstanceNetworkPerformanceOptionsRequestOrStr,
)


class LaunchTemplateNetworkPerformanceOptionsRequest(SdkBaseModel):
    bandwidth_weighting: Optional[BandwidthWeightingInstanceNetworkPerformanceOptionsRequestOrStr] = Field(
        default=UNSET, alias="BandwidthWeighting"
    )
    """Specify the bandwidth weighting option to boost the associated type of baseline bandwidth, as follows: default
    This option uses the standard bandwidth configuration for your instance type. vpc-1 This option boosts your
    networking baseline bandwidth and reduces your EBS baseline bandwidth. ebs-1 This option boosts your EBS baseline
    bandwidth and reduces your networking baseline bandwidth."""


class LaunchTemplateNetworkPerformanceOptionsRequestDict(TypedDict):
    bandwidth_weighting: NotRequired[BandwidthWeightingInstanceNetworkPerformanceOptionsRequestOrStr]
