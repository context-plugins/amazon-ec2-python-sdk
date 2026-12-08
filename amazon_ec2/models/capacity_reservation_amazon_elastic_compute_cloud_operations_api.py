from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .capacity_allocation import CapacityAllocation, CapacityAllocationDict
from .capacity_reservation_adjustment_details import (
    CapacityReservationAdjustmentDetails,
    CapacityReservationAdjustmentDetailsDict,
)
from .capacity_reservation_commitment_info import (
    CapacityReservationCommitmentInfo,
    CapacityReservationCommitmentInfoDict,
)
from .enums.adjustment_status import AdjustmentStatusOrStr
from .enums.delivery_preference import DeliveryPreferenceOrStr
from .enums.end_date_type import EndDateTypeOrStr
from .enums.instance_match_criteria import InstanceMatchCriteriaOrStr
from .enums.instance_platform import InstancePlatformOrStr
from .enums.launch_status import LaunchStatusOrStr
from .enums.reservation_type_capacity_reservation import ReservationTypeCapacityReservationOrStr
from .enums.state_active import StateActiveOrStr
from .enums.tenancy_capacity_reservation import TenancyCapacityReservationOrStr
from .enums.zero_size_preference_capacity_reservation import ZeroSizePreferenceCapacityReservationOrStr
from .interruptible_capacity_allocation_amazon_elastic_compute_cloud_operations_api import (
    InterruptibleCapacityAllocationAmazonElasticComputeCloudOperationsApi,
    InterruptibleCapacityAllocationAmazonElasticComputeCloudOperationsApiDict,
)
from .interruption_info import InterruptionInfo, InterruptionInfoDict
from .tag_model import TagModel, TagModelDict


class CapacityReservationAmazonElasticComputeCloudOperationsApi(SdkBaseModel):
    capacity_reservation_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationId")
    """The ID of the Capacity Reservation."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the Capacity Reservation."""

    capacity_reservation_arn: Optional[str] = Field(default=UNSET, alias="CapacityReservationArn")
    """The Amazon Resource Name (ARN) of the Capacity Reservation."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone in which the capacity is reserved."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The type of instance for which the Capacity Reservation reserves capacity."""

    instance_platform: Optional[InstancePlatformOrStr] = Field(default=UNSET, alias="InstancePlatform")
    """The type of operating system for which the Capacity Reservation reserves capacity."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone in which the capacity is reserved."""

    tenancy: Optional[TenancyCapacityReservationOrStr] = Field(default=UNSET, alias="Tenancy")
    """Indicates the tenancy of the Capacity Reservation. A Capacity Reservation can have one of the following tenancy
    settings: default - The Capacity Reservation is created on hardware that is shared with other Amazon Web Services
    accounts. dedicated - The Capacity Reservation is created on single-tenant hardware that is dedicated to a single
    Amazon Web Services account."""

    total_instance_count: Optional[int] = Field(default=UNSET, alias="TotalInstanceCount")
    """The total number of instances for which the Capacity Reservation reserves capacity."""

    available_instance_count: Optional[int] = Field(default=UNSET, alias="AvailableInstanceCount")
    """The remaining capacity. Indicates the number of instances that can be launched in the Capacity Reservation."""

    ebs_optimized: Optional[bool] = Field(default=UNSET, alias="EbsOptimized")
    """Indicates whether the Capacity Reservation supports EBS-optimized instances. This optimization provides dedicated
    throughput to Amazon EBS and an optimized configuration stack to provide optimal I/O performance. This optimization
    isn't available with all instance types. Additional usage charges apply when using an EBS- optimized instance."""

    ephemeral_storage: Optional[bool] = Field(default=UNSET, alias="EphemeralStorage")
    """Deprecated."""

    state: Optional[StateActiveOrStr] = Field(default=UNSET, alias="State")
    """The current state of the Capacity Reservation. A Capacity Reservation can be in one of the following states:
    active - The capacity is available for use. expired - The Capacity Reservation expired automatically at the date and
    time specified in your reservation request. The reserved capacity is no longer available for your use. cancelled -
    The Capacity Reservation was canceled. The reserved capacity is no longer available for your use. pending - The
    Capacity Reservation request was successful but the capacity provisioning is still pending. failed - The Capacity
    Reservation request has failed. A"""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The date and time the Capacity Reservation was started."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDate")
    """The date and time the Capacity Reservation expires. When a Capacity Reservation expires, the reserved capacity is
    released and you can no longer launch instances into it. The Capacity Reservation's state changes to expired when it
    reaches its end date and time."""

    end_date_type: Optional[EndDateTypeOrStr] = Field(default=UNSET, alias="EndDateType")
    """Indicates the way in which the Capacity Reservation ends. A Capacity Reservation can have one of the following
    end types: unlimited - The Capacity Reservation remains active until you explicitly cancel it. limited - The
    Capacity Reservation expires automatically at a specified date and time."""

    instance_match_criteria: Optional[InstanceMatchCriteriaOrStr] = Field(default=UNSET, alias="InstanceMatchCriteria")
    """Indicates the type of instance launches that the Capacity Reservation accepts. The options include: open - The
    Capacity Reservation accepts all instances that have matching attributes (instance type, platform, and Availability
    Zone). Instances that have matching attributes launch into the Capacity Reservation automatically without specifying
    any additional parameters. targeted - The Capacity Reservation only accepts instances that have matching attributes
    (instance type, platform, and Availability Zone), and explicitly target the Capacity Reservation. This ensures that
    only permitted instances"""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date and time the Capacity Reservation was created."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the Capacity Reservation."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Outpost on which the Capacity Reservation was created."""

    capacity_reservation_fleet_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationFleetId")
    """The ID of the Capacity Reservation Fleet to which the Capacity Reservation belongs. Only valid for Capacity
    Reservations that were created by a Capacity Reservation Fleet."""

    placement_group_arn: Optional[str] = Field(default=UNSET, alias="PlacementGroupArn")
    """The Amazon Resource Name (ARN) of the cluster placement group in which the Capacity Reservation was created. For
    more information, see Capacity Reservations for cluster placement groups in the Amazon EC2 User Guide."""

    capacity_allocations: Optional[list[CapacityAllocation]] = Field(default=UNSET, alias="CapacityAllocations")
    """Information about instance capacity usage."""

    reservation_type: Optional[ReservationTypeCapacityReservationOrStr] = Field(default=UNSET, alias="ReservationType")
    """The type of Capacity Reservation."""

    unused_reservation_billing_owner_id: Optional[str] = Field(default=UNSET, alias="UnusedReservationBillingOwnerId")
    """The ID of the Amazon Web Services account to which billing of the unused capacity of the Capacity Reservation is
    assigned."""

    commitment_info: Optional[CapacityReservationCommitmentInfo] = Field(default=UNSET, alias="CommitmentInfo")
    delivery_preference: Optional[DeliveryPreferenceOrStr] = Field(default=UNSET, alias="DeliveryPreference")
    """The delivery method for a future-dated Capacity Reservation. incremental indicates that the requested capacity is
    delivered in addition to any running instances and reserved capacity that you have in your account at the requested
    date and time."""

    capacity_block_id: Optional[str] = Field(default=UNSET, alias="CapacityBlockId")
    """The ID of the Capacity Block."""

    interruptible: Optional[bool] = Field(default=UNSET, alias="Interruptible")
    """Indicates whether this Capacity Reservation is interruptible, meaning instances may be terminated when the owner
    reclaims capacity."""

    interruptible_capacity_allocation: Optional[
        InterruptibleCapacityAllocationAmazonElasticComputeCloudOperationsApi
    ] = Field(default=UNSET, alias="InterruptibleCapacityAllocation")
    interruption_info: Optional[InterruptionInfo] = Field(default=UNSET, alias="InterruptionInfo")
    adjustment_status: Optional[AdjustmentStatusOrStr] = Field(default=UNSET, alias="AdjustmentStatus")
    """The status of the most recent modification to the Capacity Reservation. A Capacity Reservation can have one of
    the following adjustment statuses: requested - The modification was requested and is being processed. applied - The
    modification was applied to the Capacity Reservation. rejected - The modification was not applied and the Capacity
    Reservation keeps its existing configuration. This field is not returned if the Capacity Reservation has never been
    modified."""

    adjustment_details: Optional[CapacityReservationAdjustmentDetails] = Field(default=UNSET, alias="AdjustmentDetails")
    original_start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="OriginalStartDate")
    """The start date that you originally requested for the Capacity Reservation, in the ISO8601 format in the UTC time
    zone (YYYY-MM-DDThh:mm:ss.sssZ). This value doesn't change when you push out the start date."""

    zero_size_preference: Optional[ZeroSizePreferenceCapacityReservationOrStr] = Field(
        default=UNSET, alias="ZeroSizePreference"
    )
    """The zero-size preference configured for the interruptible Capacity Reservation. A value of retain keeps the
    interruptible Capacity Reservation active at zero capacity when you reduce its allocation to zero. A value of
    default cancels the interruptible Capacity Reservation when you reduce its allocation to zero."""

    launch_status: Optional[LaunchStatusOrStr] = Field(default=UNSET, alias="LaunchStatus")
    """Only supported for UltraServers. Indicates whether you can launch instances into the Capacity Reservation. A
    Capacity Reservation can have the following launch statuses: launchable - You can launch instances into the Capacity
    Reservation. unlaunchable - You can't launch instances into the Capacity Reservation. For example, the Capacity
    Reservation is not active."""


class CapacityReservationAmazonElasticComputeCloudOperationsApiDict(TypedDict):
    capacity_reservation_id: NotRequired[str]
    owner_id: NotRequired[str]
    capacity_reservation_arn: NotRequired[str]
    availability_zone_id: NotRequired[str]
    instance_type: NotRequired[str]
    instance_platform: NotRequired[InstancePlatformOrStr]
    availability_zone: NotRequired[str]
    tenancy: NotRequired[TenancyCapacityReservationOrStr]
    total_instance_count: NotRequired[int]
    available_instance_count: NotRequired[int]
    ebs_optimized: NotRequired[bool]
    ephemeral_storage: NotRequired[bool]
    state: NotRequired[StateActiveOrStr]
    start_date: NotRequired[RFC3339DateTime]
    end_date: NotRequired[RFC3339DateTime]
    end_date_type: NotRequired[EndDateTypeOrStr]
    instance_match_criteria: NotRequired[InstanceMatchCriteriaOrStr]
    create_date: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
    outpost_arn: NotRequired[str]
    capacity_reservation_fleet_id: NotRequired[str]
    placement_group_arn: NotRequired[str]
    capacity_allocations: NotRequired[list[CapacityAllocationDict]]
    reservation_type: NotRequired[ReservationTypeCapacityReservationOrStr]
    unused_reservation_billing_owner_id: NotRequired[str]
    commitment_info: NotRequired[CapacityReservationCommitmentInfoDict]
    delivery_preference: NotRequired[DeliveryPreferenceOrStr]
    capacity_block_id: NotRequired[str]
    interruptible: NotRequired[bool]
    interruptible_capacity_allocation: NotRequired[
        InterruptibleCapacityAllocationAmazonElasticComputeCloudOperationsApiDict
    ]
    interruption_info: NotRequired[InterruptionInfoDict]
    adjustment_status: NotRequired[AdjustmentStatusOrStr]
    adjustment_details: NotRequired[CapacityReservationAdjustmentDetailsDict]
    original_start_date: NotRequired[RFC3339DateTime]
    zero_size_preference: NotRequired[ZeroSizePreferenceCapacityReservationOrStr]
    launch_status: NotRequired[LaunchStatusOrStr]
