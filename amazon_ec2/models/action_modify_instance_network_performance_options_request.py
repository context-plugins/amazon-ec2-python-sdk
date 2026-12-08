from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.bandwidth_weighting_variant_xywwzq import BandwidthWeightingVariantXywwzqOrStr


class ActionModifyInstanceNetworkPerformanceOptionsRequest(SdkBaseModel):
    action: Literal["ModifyInstanceNetworkPerformanceOptions"] = Field(
        default="ModifyInstanceNetworkPerformanceOptions", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance to update."""

    bandwidth_weighting: BandwidthWeightingVariantXywwzqOrStr = Field(alias="BandwidthWeighting")
    """Specify the bandwidth weighting option to boost the associated type of baseline bandwidth, as follows: default
    This option uses the standard bandwidth configuration for your instance type. vpc-1 This option boosts your
    networking baseline bandwidth and reduces your EBS baseline bandwidth. ebs-1 This option boosts your EBS baseline
    bandwidth and reduces your networking baseline bandwidth."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyInstanceNetworkPerformanceOptionsRequestDict(TypedDict):
    action: Literal["ModifyInstanceNetworkPerformanceOptions"]
    version: Literal["2016-11-15"]
    instance_id: str
    bandwidth_weighting: BandwidthWeightingVariantXywwzqOrStr
    dry_run: NotRequired[bool]
