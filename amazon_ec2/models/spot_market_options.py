from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_interruption_behavior_amazon_elastic_compute_cloud_instances_api import (
    InstanceInterruptionBehaviorAmazonElasticComputeCloudInstancesApiOrStr,
)
from .enums.spot_instance_type import SpotInstanceTypeOrStr


class SpotMarketOptions(SdkBaseModel):
    max_price: Optional[str] = Field(default=UNSET, alias="MaxPrice")
    """The maximum hourly price that you're willing to pay for a Spot Instance. We do not recommend using this parameter
    because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot
    price. If you specify a maximum price, your Spot Instances will be interrupted more frequently than if you do not
    specify this parameter. If you specify a maximum price, it must be more than USD $0.001. Specifying a value below
    USD $0.001 will result in an InvalidParameterValue error message."""

    spot_instance_type: Optional[SpotInstanceTypeOrStr] = Field(default=UNSET, alias="SpotInstanceType")
    """The Spot Instance request type. For RunInstances, persistent Spot Instance requests are only supported when the
    instance interruption behavior is either hibernate or stop."""

    block_duration_minutes: Optional[int] = Field(default=UNSET, alias="BlockDurationMinutes")
    """Deprecated."""

    valid_until: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidUntil")
    """The end date of the request, in UTC format (YYYY-MM-DDTHH:MM:SSZ). Supported only for persistent requests. For a
    persistent request, the request remains active until the ValidUntil date and time is reached. Otherwise, the request
    remains active until you cancel it. For a one-time request, ValidUntil is not supported. The request remains active
    until all instances launch or you cancel the request."""

    instance_interruption_behavior: Optional[
        InstanceInterruptionBehaviorAmazonElasticComputeCloudInstancesApiOrStr
    ] = Field(default=UNSET, alias="InstanceInterruptionBehavior")
    """The behavior when a Spot Instance is interrupted. If Configured (for HibernationOptions ) is set to true, the
    InstanceInterruptionBehavior parameter is automatically set to hibernate. If you set it to stop or terminate, you'll
    get an error. If Configured (for HibernationOptions ) is set to false or null, the InstanceInterruptionBehavior
    parameter is automatically set to terminate. You can also set it to stop or hibernate. For more information, see
    Interruption behavior in the Amazon EC2 User Guide."""


class SpotMarketOptionsDict(TypedDict):
    max_price: NotRequired[str]
    spot_instance_type: NotRequired[SpotInstanceTypeOrStr]
    block_duration_minutes: NotRequired[int]
    valid_until: NotRequired[RFC3339DateTime]
    instance_interruption_behavior: NotRequired[InstanceInterruptionBehaviorAmazonElasticComputeCloudInstancesApiOrStr]
