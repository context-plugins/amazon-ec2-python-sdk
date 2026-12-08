from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.delivery_preference_variant_apisep import DeliveryPreferenceVariantApisepOrStr
from .enums.end_date_type_variant_wkasrq import EndDateTypeVariantWkasrqOrStr
from .enums.instance_match_criteria_variant_ajwblb import InstanceMatchCriteriaVariantAjwblbOrStr
from .enums.instance_platform_variant_fjzewc import InstancePlatformVariantFjzewcOrStr
from .enums.tenancy import TenancyOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateCapacityReservationRequest(SdkBaseModel):
    action: Literal["CreateCapacityReservation"] = Field(default="CreateCapacityReservation", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensure Idempotency."""

    instance_type: str = Field(alias="InstanceType")
    """The instance type for which to reserve capacity. You can request future-dated Capacity Reservations for instance
    types in the C, M, R, I, T, and G instance families only. For more information, see Instance types in the Amazon EC2
    User Guide."""

    instance_platform: InstancePlatformVariantFjzewcOrStr = Field(alias="InstancePlatform")
    """The type of operating system for which to reserve capacity."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone in which to create the Capacity Reservation."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone in which to create the Capacity Reservation."""

    tenancy: Optional[TenancyOrStr] = Field(default=UNSET, alias="Tenancy")
    """Indicates the tenancy of the Capacity Reservation. A Capacity Reservation can have one of the following tenancy
    settings: default - The Capacity Reservation is created on hardware that is shared with other Amazon Web Services
    accounts. dedicated - The Capacity Reservation is created on single-tenant hardware that is dedicated to a single
    Amazon Web Services account."""

    instance_count: int = Field(alias="InstanceCount")
    """The number of instances for which to reserve capacity. You can request future-dated Capacity Reservations for an
    instance count with a minimum of 32 vCPUs. For example, if you request a future-dated Capacity Reservation for
    m5.xlarge instances, you must request at least 8 instances (8 * m5.xlarge = 32 vCPUs). Valid range: 1 - 1000"""

    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """Indicates whether the Capacity Reservation supports EBS-optimized instances. This optimization provides dedicated
    throughput to Amazon EBS and an optimized configuration stack to provide optimal I/O performance. This optimization
    isn't available with all instance types. Additional usage charges apply when using an EBS- optimized instance."""

    ephemeral_storage: Optional[bool] = Field(default=UNSET, alias="EphemeralStorage")
    """Deprecated."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDate")
    """The date and time at which the Capacity Reservation expires. When a Capacity Reservation expires, the reserved
    capacity is released and you can no longer launch instances into it. The Capacity Reservation's state changes to
    expired when it reaches its end date and time. You must provide an EndDate value if EndDateType is limited. Omit
    EndDate if EndDateType is unlimited. If the EndDateType is limited, the Capacity Reservation is cancelled within an
    hour from the specified time. For example, if you specify 5/31/2019, 13:30:55, the Capacity Reservation is
    guaranteed to end between 13:30:55 and 1"""

    end_date_type: Optional[EndDateTypeVariantWkasrqOrStr] = Field(default=UNSET, alias="EndDateType")
    """Indicates the way in which the Capacity Reservation ends. A Capacity Reservation can have one of the following
    end types: unlimited - The Capacity Reservation remains active until you explicitly cancel it. Do not provide an
    EndDate if the EndDateType is unlimited. limited - The Capacity Reservation expires automatically at a specified
    date and time. You must provide an EndDate value if the EndDateType value is limited."""

    instance_match_criteria: Optional[InstanceMatchCriteriaVariantAjwblbOrStr] = Field(
        default=UNSET, alias="InstanceMatchCriteria"
    )
    """Indicates the type of instance launches that the Capacity Reservation accepts. The options include: open - The
    Capacity Reservation automatically matches all instances that have matching attributes (instance type, platform, and
    Availability Zone). Instances that have matching attributes run in the Capacity Reservation automatically without
    specifying any additional parameters. targeted - The Capacity Reservation only accepts instances that have matching
    attributes (instance type, platform, and Availability Zone), and explicitly target the Capacity Reservation. This
    ensures that only permitted"""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the Capacity Reservation during launch."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """Not supported for future-dated Capacity Reservations. The Amazon Resource Name (ARN) of the Outpost on which to
    create the Capacity Reservation."""

    placement_group_arn: Optional[str] = Field(default=UNSET, alias="PlacementGroupArn")
    """Not supported for future-dated Capacity Reservations. The Amazon Resource Name (ARN) of the cluster placement
    group in which to create the Capacity Reservation. For more information, see Capacity Reservations for cluster
    placement groups in the Amazon EC2 User Guide."""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """Required for future-dated Capacity Reservations only. To create a Capacity Reservation for immediate use, omit
    this parameter. The date and time at which the future-dated Capacity Reservation should become available for use, in
    the ISO8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ). You can request a future-dated Capacity
    Reservation between 5 and 120 days in advance."""

    commitment_duration: Optional[int] = Field(default=UNSET, alias="CommitmentDuration")
    """Required for future-dated Capacity Reservations only. To create a Capacity Reservation for immediate use, omit
    this parameter. Specify a commitment duration, in seconds, for the future-dated Capacity Reservation. The commitment
    duration is a minimum duration for which you commit to having the future-dated Capacity Reservation in the active
    state in your account after it has been delivered. For more information, see Commitment duration."""

    delivery_preference: Optional[DeliveryPreferenceVariantApisepOrStr] = Field(
        default=UNSET, alias="DeliveryPreference"
    )
    """Required for future-dated Capacity Reservations only. To create a Capacity Reservation for immediate use, omit
    this parameter. Indicates that the requested capacity will be delivered in addition to any running instances or
    reserved capacity that you have in your account at the requested date and time. The only supported value is
    incremental."""


class ActionCreateCapacityReservationRequestDict(TypedDict):
    action: Literal["CreateCapacityReservation"]
    version: Literal["2016-11-15"]
    client_token: NotRequired[str]
    instance_type: str
    instance_platform: InstancePlatformVariantFjzewcOrStr
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    tenancy: NotRequired[TenancyOrStr]
    instance_count: int
    ebs_optimized: NotRequired[bool]
    ephemeral_storage: NotRequired[bool]
    end_date: NotRequired[RFC3339DateTime]
    end_date_type: NotRequired[EndDateTypeVariantWkasrqOrStr]
    instance_match_criteria: NotRequired[InstanceMatchCriteriaVariantAjwblbOrStr]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
    outpost_arn: NotRequired[str]
    placement_group_arn: NotRequired[str]
    start_date: NotRequired[RFC3339DateTime]
    commitment_duration: NotRequired[int]
    delivery_preference: NotRequired[DeliveryPreferenceVariantApisepOrStr]
