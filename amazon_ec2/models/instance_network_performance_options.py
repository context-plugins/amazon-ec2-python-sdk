from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.bandwidth_weighting import BandwidthWeightingOrStr


class InstanceNetworkPerformanceOptions(SdkBaseModel):
    bandwidth_weighting: Optional[BandwidthWeightingOrStr] = Field(default=UNSET, alias="BandwidthWeighting")
    """When you configure network bandwidth weighting, you can boost your baseline bandwidth for either networking or
    EBS by up to 25%. The total available baseline bandwidth for your instance remains the same. The default option uses
    the standard bandwidth configuration for your instance type."""


class InstanceNetworkPerformanceOptionsDict(TypedDict):
    bandwidth_weighting: NotRequired[BandwidthWeightingOrStr]
