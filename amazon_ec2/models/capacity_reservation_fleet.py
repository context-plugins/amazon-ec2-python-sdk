from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_match_criteria_amazon_elastic_compute_cloud_capacity_reservation_fleet_api import (
    InstanceMatchCriteriaAmazonElasticComputeCloudCapacityReservationFleetApiOrStr,
)
from .enums.state_amazon_elastic_compute_cloud_capacity_reservation_fleet_api import (
    StateAmazonElasticComputeCloudCapacityReservationFleetApiOrStr,
)
from .enums.tenancy_amazon_elastic_compute_cloud_capacity_reservation_fleet_api import (
    TenancyAmazonElasticComputeCloudCapacityReservationFleetApiOrStr,
)
from .fleet_capacity_reservation import FleetCapacityReservation, FleetCapacityReservationDict
from .instance_requirements_request import InstanceRequirementsRequest, InstanceRequirementsRequestDict
from .tag_model import TagModel, TagModelDict


class CapacityReservationFleet(SdkBaseModel):
    capacity_reservation_fleet_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationFleetId")
    """The ID of the Capacity Reservation Fleet."""

    capacity_reservation_fleet_arn: Optional[str] = Field(default=UNSET, alias="CapacityReservationFleetArn")
    """The ARN of the Capacity Reservation Fleet."""

    state: Optional[StateAmazonElasticComputeCloudCapacityReservationFleetApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the Capacity Reservation Fleet. Possible states include: submitted - The Capacity Reservation Fleet
    request has been submitted and Amazon Elastic Compute Cloud is preparing to create the Capacity Reservations.
    modifying - The Capacity Reservation Fleet is being modified. The Fleet remains in this state until the modification
    is complete. active - The Capacity Reservation Fleet has fulfilled its total target capacity and it is attempting to
    maintain this capacity. The Fleet remains in this state until it is modified or deleted. partially_fulfilled - The
    Capacity Reservation Fleet h"""

    total_target_capacity: Optional[int] = Field(default=UNSET, alias="TotalTargetCapacity")
    """The total number of capacity units for which the Capacity Reservation Fleet reserves capacity. For more
    information, see Total target capacity in the Amazon EC2 User Guide."""

    total_fulfilled_capacity: Optional[float] = Field(default=UNSET, alias="TotalFulfilledCapacity")
    """The capacity units that have been fulfilled."""

    tenancy: Optional[TenancyAmazonElasticComputeCloudCapacityReservationFleetApiOrStr] = Field(
        default=UNSET, alias="Tenancy"
    )
    """The tenancy of the Capacity Reservation Fleet. Tenancies include: default - The Capacity Reservation Fleet is
    created on hardware that is shared with other Amazon Web Services accounts. dedicated - The Capacity Reservation
    Fleet is created on single-tenant hardware that is dedicated to a single Amazon Web Services account."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDate")
    """The date and time at which the Capacity Reservation Fleet expires."""

    create_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateTime")
    """The date and time at which the Capacity Reservation Fleet was created."""

    instance_match_criteria: Optional[
        InstanceMatchCriteriaAmazonElasticComputeCloudCapacityReservationFleetApiOrStr
    ] = Field(default=UNSET, alias="InstanceMatchCriteria")
    """Indicates the type of instance launches that the Capacity Reservation Fleet accepts. All Capacity Reservations in
    the Fleet inherit this instance matching criteria. Currently, Capacity Reservation Fleets support open instance
    matching criteria only. This means that instances that have matching attributes (instance type, platform, and
    Availability Zone) run in the Capacity Reservations automatically. Instances do not need to explicitly target a
    Capacity Reservation Fleet to use its reserved capacity."""

    allocation_strategy: Optional[str] = Field(default=UNSET, alias="AllocationStrategy")
    """The strategy used by the Capacity Reservation Fleet to determine which of the specified instance types to use.
    For more information, see For more information, see Allocation strategy in the Amazon EC2 User Guide."""

    instance_type_specifications: Optional[list[FleetCapacityReservation]] = Field(
        default=UNSET, alias="InstanceTypeSpecifications"
    )
    """Information about the instance types for which to reserve the capacity."""

    instance_requirements: Optional[InstanceRequirementsRequest] = Field(default=UNSET, alias="InstanceRequirements")
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """Reserved for internal use."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """Reserved for internal use."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags assigned to the Capacity Reservation Fleet."""


class CapacityReservationFleetDict(TypedDict):
    capacity_reservation_fleet_id: NotRequired[str]
    capacity_reservation_fleet_arn: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudCapacityReservationFleetApiOrStr]
    total_target_capacity: NotRequired[int]
    total_fulfilled_capacity: NotRequired[float]
    tenancy: NotRequired[TenancyAmazonElasticComputeCloudCapacityReservationFleetApiOrStr]
    end_date: NotRequired[RFC3339DateTime]
    create_time: NotRequired[RFC3339DateTime]
    instance_match_criteria: NotRequired[InstanceMatchCriteriaAmazonElasticComputeCloudCapacityReservationFleetApiOrStr]
    allocation_strategy: NotRequired[str]
    instance_type_specifications: NotRequired[list[FleetCapacityReservationDict]]
    instance_requirements: NotRequired[InstanceRequirementsRequestDict]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
