from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.bandwidth_weighting_launch_template_network_performance_options import (
    BandwidthWeightingLaunchTemplateNetworkPerformanceOptionsOrStr,
)


class LaunchTemplateNetworkPerformanceOptions(SdkBaseModel):
    bandwidth_weighting: Optional[BandwidthWeightingLaunchTemplateNetworkPerformanceOptionsOrStr] = Field(
        default=UNSET, alias="BandwidthWeighting"
    )
    """When you configure network bandwidth weighting, you can boost baseline bandwidth for either networking or EBS by
    up to 25%. The total available baseline bandwidth for your instance remains the same. The default option uses the
    standard bandwidth configuration for your instance type."""


class LaunchTemplateNetworkPerformanceOptionsDict(TypedDict):
    bandwidth_weighting: NotRequired[BandwidthWeightingLaunchTemplateNetworkPerformanceOptionsOrStr]
