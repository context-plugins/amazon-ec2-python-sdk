from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_interruption_behavior_amazon_elastic_compute_cloud_launch_template_version_api import (
    InstanceInterruptionBehaviorAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr,
)
from .enums.spot_instance_type_amazon_elastic_compute_cloud_launch_template_version_api import (
    SpotInstanceTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr,
)


class LaunchTemplateSpotMarketOptionsRequest(SdkBaseModel):
    max_price: Optional[str] = Field(default=UNSET, alias="MaxPrice")
    """The maximum hourly price you're willing to pay for a Spot Instance. We do not recommend using this parameter
    because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot
    price. If you do specify this parameter, it must be more than USD $0.001. Specifying a value below USD $0.001 will
    result in an InvalidParameterValue error message when the launch template is used to launch an instance. If you
    specify a maximum price, your Spot Instances will be interrupted more frequently than if you do not specify this
    parameter."""

    spot_instance_type: Optional[SpotInstanceTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr] = Field(
        default=UNSET, alias="SpotInstanceType"
    )
    """The Spot Instance request type."""

    block_duration_minutes: Optional[int] = Field(default=UNSET, alias="BlockDurationMinutes")
    """Deprecated."""

    valid_until: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidUntil")
    """The end date of the request, in UTC format (YYYY-MM-DDTHH:MM:SSZ). Supported only for persistent requests. For a
    persistent request, the request remains active until the ValidUntil date and time is reached. Otherwise, the request
    remains active until you cancel it. For a one-time request, ValidUntil is not supported. The request remains active
    until all instances launch or you cancel the request. Default: 7 days from the current date"""

    instance_interruption_behavior: Optional[
        InstanceInterruptionBehaviorAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr
    ] = Field(default=UNSET, alias="InstanceInterruptionBehavior")
    """The behavior when a Spot Instance is interrupted. The default is terminate."""


class LaunchTemplateSpotMarketOptionsRequestDict(TypedDict):
    max_price: NotRequired[str]
    spot_instance_type: NotRequired[SpotInstanceTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr]
    block_duration_minutes: NotRequired[int]
    valid_until: NotRequired[RFC3339DateTime]
    instance_interruption_behavior: NotRequired[
        InstanceInterruptionBehaviorAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr
    ]
