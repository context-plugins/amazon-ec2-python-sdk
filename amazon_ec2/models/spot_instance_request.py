from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_interruption_behavior_launch_template_spot_market_options import (
    InstanceInterruptionBehaviorLaunchTemplateSpotMarketOptionsOrStr,
)
from .enums.product_description_spot_instance_request import ProductDescriptionSpotInstanceRequestOrStr
from .enums.state_spot_instance_request import StateSpotInstanceRequestOrStr
from .enums.type_spot_instance_request import TypeSpotInstanceRequestOrStr
from .launch_specification import LaunchSpecification, LaunchSpecificationDict
from .spot_instance_state_fault import SpotInstanceStateFault, SpotInstanceStateFaultDict
from .spot_instance_status import SpotInstanceStatus, SpotInstanceStatusDict
from .tag_model import TagModel, TagModelDict


class SpotInstanceRequest(SdkBaseModel):
    actual_block_hourly_price: Optional[str] = Field(default=UNSET, alias="ActualBlockHourlyPrice")
    """Deprecated."""

    availability_zone_group: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneGroup")
    """The Availability Zone group. If you specify the same Availability Zone group for all Spot Instance requests, all
    Spot Instances are launched in the same Availability Zone."""

    block_duration_minutes: Optional[int] = Field(default=UNSET, alias="BlockDurationMinutes")
    """Deprecated."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The date and time when the Spot Instance request was created, in UTC format (for example,
    YYYY-MM-DDTHH:MM:SSZ)."""

    fault: Optional[SpotInstanceStateFault] = Field(default=UNSET, alias="Fault")
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The instance ID, if an instance has been launched to fulfill the Spot Instance request."""

    launch_group: Optional[str] = Field(default=UNSET, alias="LaunchGroup")
    """The instance launch group. Launch groups are Spot Instances that launch together and terminate together."""

    launch_specification: Optional[LaunchSpecification] = Field(default=UNSET, alias="LaunchSpecification")
    launched_availability_zone: Optional[str] = Field(default=UNSET, alias="LaunchedAvailabilityZone")
    """The Availability Zone in which the request is launched. Either launchedAvailabilityZone or
    launchedAvailabilityZoneId can be specified, but not both"""

    launched_availability_zone_id: Optional[str] = Field(default=UNSET, alias="LaunchedAvailabilityZoneId")
    """The ID of the Availability Zone in which the request is launched. Either launchedAvailabilityZone or
    launchedAvailabilityZoneId can be specified, but not both"""

    product_description: Optional[ProductDescriptionSpotInstanceRequestOrStr] = Field(
        default=UNSET, alias="ProductDescription"
    )
    """The product description associated with the Spot Instance."""

    spot_instance_request_id: Optional[str] = Field(default=UNSET, alias="SpotInstanceRequestId")
    """The ID of the Spot Instance request."""

    spot_price: Optional[str] = Field(default=UNSET, alias="SpotPrice")
    """The maximum price per unit hour that you are willing to pay for a Spot Instance. We do not recommend using this
    parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the
    current Spot price. If you specify a maximum price, your instances will be interrupted more frequently than if you
    do not specify this parameter."""

    state: Optional[StateSpotInstanceRequestOrStr] = Field(default=UNSET, alias="State")
    """The state of the Spot Instance request. Spot request status information helps track your Spot Instance requests.
    For more information, see Spot request status in the Amazon EC2 User Guide."""

    status: Optional[SpotInstanceStatus] = Field(default=UNSET, alias="Status")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the resource."""

    type_: Optional[TypeSpotInstanceRequestOrStr] = Field(default=UNSET, alias="Type")
    """The Spot Instance request type."""

    valid_from: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidFrom")
    """The start date of the request, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). The request becomes active at
    this date and time."""

    valid_until: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ValidUntil")
    """The end date of the request, in UTC format (YYYY-MM-DDTHH:MM:SSZ). For a persistent request, the request remains
    active until the validUntil date and time is reached. Otherwise, the request remains active until you cancel it. For
    a one-time request, the request remains active until all instances launch, the request is canceled, or the
    validUntil date and time is reached. By default, the request is valid for 7 days from the date the request was
    created."""

    instance_interruption_behavior: Optional[InstanceInterruptionBehaviorLaunchTemplateSpotMarketOptionsOrStr] = Field(
        default=UNSET, alias="InstanceInterruptionBehavior"
    )
    """The behavior when a Spot Instance is interrupted."""


class SpotInstanceRequestDict(TypedDict):
    actual_block_hourly_price: NotRequired[str]
    availability_zone_group: NotRequired[str]
    block_duration_minutes: NotRequired[int]
    create_time: NotRequired[RFC3339DateTime]
    fault: NotRequired[SpotInstanceStateFaultDict]
    instance_id: NotRequired[str]
    launch_group: NotRequired[str]
    launch_specification: NotRequired[LaunchSpecificationDict]
    launched_availability_zone: NotRequired[str]
    launched_availability_zone_id: NotRequired[str]
    product_description: NotRequired[ProductDescriptionSpotInstanceRequestOrStr]
    spot_instance_request_id: NotRequired[str]
    spot_price: NotRequired[str]
    state: NotRequired[StateSpotInstanceRequestOrStr]
    status: NotRequired[SpotInstanceStatusDict]
    tags: NotRequired[list[TagModelDict]]
    type_: NotRequired[TypeSpotInstanceRequestOrStr]
    valid_from: NotRequired[RFC3339DateTime]
    valid_until: NotRequired[RFC3339DateTime]
    instance_interruption_behavior: NotRequired[InstanceInterruptionBehaviorLaunchTemplateSpotMarketOptionsOrStr]
