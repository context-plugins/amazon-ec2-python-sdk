from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_interruption_behavior_launch_template_spot_market_options import (
    InstanceInterruptionBehaviorLaunchTemplateSpotMarketOptionsOrStr,
)
from .enums.spot_instance_type_amazon_elastic_compute_cloud_launch_template_version_api import (
    SpotInstanceTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr,
)


class LaunchTemplateSpotMarketOptions(SdkBaseModel):
    max_price: Optional[str] = Field(default=UNSET, alias="MaxPrice")
    """The maximum hourly price you're willing to pay for a Spot Instance. We do not recommend using this parameter
    because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot
    price. If you do specify this parameter, it must be more than USD $0.001. Specifying a value below USD $0.001 will
    result in an InvalidParameterValue error message when the launch template is used to launch an instance."""

    spot_instance_type: Optional[SpotInstanceTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr] = Field(
        default=UNSET, alias="SpotInstanceType"
    )
    """The Spot Instance request type."""

    block_duration_minutes: Optional[int] = Field(default=UNSET, alias="BlockDurationMinutes")
    """The required duration for the Spot Instances (also known as Spot blocks), in minutes. This value must be a
    multiple of 60 (60, 120, 180, 240, 300, or 360)."""

    valid_until: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidUntil")
    """The end date of the request. For a one-time request, the request remains active until all instances launch, the
    request is canceled, or this date is reached. If the request is persistent, it remains active until it is canceled
    or this date and time is reached."""

    instance_interruption_behavior: Optional[InstanceInterruptionBehaviorLaunchTemplateSpotMarketOptionsOrStr] = Field(
        default=UNSET, alias="InstanceInterruptionBehavior"
    )
    """The behavior when a Spot Instance is interrupted."""


class LaunchTemplateSpotMarketOptionsDict(TypedDict):
    max_price: NotRequired[str]
    spot_instance_type: NotRequired[SpotInstanceTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr]
    block_duration_minutes: NotRequired[int]
    valid_until: NotRequired[RFC3339DateTime]
    instance_interruption_behavior: NotRequired[InstanceInterruptionBehaviorLaunchTemplateSpotMarketOptionsOrStr]
