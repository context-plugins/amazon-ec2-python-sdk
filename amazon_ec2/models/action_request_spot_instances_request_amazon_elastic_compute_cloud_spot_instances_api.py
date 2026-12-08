from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_interruption_behavior_variant_ikysgy import InstanceInterruptionBehaviorVariantIkysgyOrStr
from .enums.type_variant_xbltgb import TypeVariantXbltgbOrStr
from .request_spot_launch_specification import RequestSpotLaunchSpecification, RequestSpotLaunchSpecificationDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApi(SdkBaseModel):
    action: Literal["RequestSpotInstances"] = Field(default="RequestSpotInstances", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    launch_specification: Optional[RequestSpotLaunchSpecification] = Field(default=UNSET, alias="LaunchSpecification")
    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The key-value pair for tagging the Spot Instance request on creation. The value for ResourceType must be
    spot-instances-request, otherwise the Spot Instance request fails. To tag the Spot Instance request after it has
    been created, see CreateTags."""

    instance_interruption_behavior: Optional[InstanceInterruptionBehaviorVariantIkysgyOrStr] = Field(
        default=UNSET, alias="InstanceInterruptionBehavior"
    )
    """The behavior when a Spot Instance is interrupted. The default is terminate."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    spot_price: Optional[str] = Field(default=UNSET, alias="SpotPrice")
    """The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this
    parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the
    current Spot price. If you specify a maximum price, your instances will be interrupted more frequently than if you
    do not specify this parameter."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency in Amazon EC2 API requests in the Amazon EC2 User Guide."""

    instance_count: Optional[int] = Field(default=UNSET, alias="InstanceCount")
    """The maximum number of Spot Instances to launch. Default: 1"""

    type_: Optional[TypeVariantXbltgbOrStr] = Field(default=UNSET, alias="Type")
    """The Spot Instance request type. Default: one-time"""

    valid_from: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidFrom")
    """The start date of the request. If this is a one-time request, the request becomes active at this date and time
    and remains active until all instances launch, the request expires, or the request is canceled. If the request is
    persistent, the request becomes active at this date and time and remains active until it expires or is canceled. The
    specified start date and time cannot be equal to the current date and time. You must specify a start date and time
    that occurs after the current date and time."""

    valid_until: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidUntil")
    """The end date of the request, in UTC format (YYYY-MM-DDTHH:MM:SSZ). For a persistent request, the request remains
    active until the ValidUntil date and time is reached. Otherwise, the request remains active until you cancel it. For
    a one-time request, the request remains active until all instances launch, the request is canceled, or the
    ValidUntil date and time is reached. By default, the request is valid for 7 days from the date the request was
    created."""

    launch_group: Optional[str] = Field(default=UNSET, alias="LaunchGroup")
    """The instance launch group. Launch groups are Spot Instances that launch together and terminate together. Default:
    Instances are launched and terminated individually"""

    availability_zone_group: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneGroup")
    """The user-specified name for a logical grouping of requests. When you specify an Availability Zone group in a Spot
    Instance request, all Spot Instances in the request are launched in the same Availability Zone. Instance proximity
    is maintained with this parameter, but the choice of Availability Zone is not. The group applies only to requests
    for Spot Instances of the same instance type. Any additional Spot Instance requests that are specified with the same
    Availability Zone group name are launched in that same Availability Zone, as long as at least one instance from the
    group is still active. I"""

    block_duration_minutes: Optional[int] = Field(default=UNSET, alias="BlockDurationMinutes")
    """Deprecated."""


class ActionRequestSpotInstancesRequestAmazonElasticComputeCloudSpotInstancesApiDict(TypedDict):
    action: Literal["RequestSpotInstances"]
    version: Literal["2016-11-15"]
    launch_specification: NotRequired[RequestSpotLaunchSpecificationDict]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    instance_interruption_behavior: NotRequired[InstanceInterruptionBehaviorVariantIkysgyOrStr]
    dry_run: NotRequired[bool]
    spot_price: NotRequired[str]
    client_token: NotRequired[str]
    instance_count: NotRequired[int]
    type_: NotRequired[TypeVariantXbltgbOrStr]
    valid_from: NotRequired[RFC3339DateTime]
    valid_until: NotRequired[RFC3339DateTime]
    launch_group: NotRequired[str]
    availability_zone_group: NotRequired[str]
    block_duration_minutes: NotRequired[int]
