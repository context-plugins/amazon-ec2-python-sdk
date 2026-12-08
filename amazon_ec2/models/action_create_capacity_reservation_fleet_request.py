from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.instance_match_criteria_amazon_elastic_compute_cloud_capacity_reservation_fleet_api import (
    InstanceMatchCriteriaAmazonElasticComputeCloudCapacityReservationFleetApiOrStr,
)
from .enums.tenancy_variant_zqhcoa import TenancyVariantZqhcoaOrStr
from .instance_requirements_request import InstanceRequirementsRequest, InstanceRequirementsRequestDict
from .reservation_fleet_instance_specification import (
    ReservationFleetInstanceSpecification,
    ReservationFleetInstanceSpecificationDict,
)
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateCapacityReservationFleetRequest(SdkBaseModel):
    action: Literal["CreateCapacityReservationFleet"] = Field(default="CreateCapacityReservationFleet", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    allocation_strategy: Optional[str] = Field(default=UNSET, alias="AllocationStrategy")
    """The strategy used by the Capacity Reservation Fleet to determine which of the specified instance types to use.
    Currently, only the prioritized allocation strategy is supported. For more information, see Allocation strategy in
    the Amazon EC2 User Guide. Valid values: prioritized"""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensure Idempotency."""

    instance_type_specifications: Optional[list[ReservationFleetInstanceSpecification]] = Field(
        default=UNSET, alias="InstanceTypeSpecifications"
    )
    """Information about the instance types for which to reserve the capacity."""

    instance_requirements: Optional[InstanceRequirementsRequest] = Field(default=UNSET, alias="InstanceRequirements")
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """Reserved for internal use."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """Reserved for internal use."""

    tenancy: Optional[TenancyVariantZqhcoaOrStr] = Field(default=UNSET, alias="Tenancy")
    """Indicates the tenancy of the Capacity Reservation Fleet. All Capacity Reservations in the Fleet inherit this
    tenancy. The Capacity Reservation Fleet can have one of the following tenancy settings: default - The Capacity
    Reservation Fleet is created on hardware that is shared with other Amazon Web Services accounts. dedicated - The
    Capacity Reservations are created on single-tenant hardware that is dedicated to a single Amazon Web Services
    account."""

    total_target_capacity: int = Field(alias="TotalTargetCapacity")
    """The total number of capacity units to be reserved by the Capacity Reservation Fleet. This value, together with
    the instance type weights that you assign to each instance type used by the Fleet determine the number of instances
    for which the Fleet reserves capacity. Both values are based on units that make sense for your workload. For more
    information, see Total target capacity in the Amazon EC2 User Guide."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDate")
    """The date and time at which the Capacity Reservation Fleet expires. When the Capacity Reservation Fleet expires,
    its state changes to expired and all of the Capacity Reservations in the Fleet expire. The Capacity Reservation
    Fleet expires within an hour after the specified time. For example, if you specify 5/31/2019, 13:30:55, the Capacity
    Reservation Fleet is guaranteed to expire between 13:30:55 and 14:30:55 on 5/31/2019."""

    instance_match_criteria: Optional[
        InstanceMatchCriteriaAmazonElasticComputeCloudCapacityReservationFleetApiOrStr
    ] = Field(default=UNSET, alias="InstanceMatchCriteria")
    """Indicates the type of instance launches that the Capacity Reservation Fleet accepts. All Capacity Reservations in
    the Fleet inherit this instance matching criteria. Currently, Capacity Reservation Fleets support open instance
    matching criteria only. This means that instances that have matching attributes (instance type, platform, and
    Availability Zone) run in the Capacity Reservations automatically. Instances do not need to explicitly target a
    Capacity Reservation Fleet to use its reserved capacity."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the Capacity Reservation Fleet. The tags are automatically assigned to the Capacity
    Reservations in the Fleet."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateCapacityReservationFleetRequestDict(TypedDict):
    action: Literal["CreateCapacityReservationFleet"]
    version: Literal["2016-11-15"]
    allocation_strategy: NotRequired[str]
    client_token: NotRequired[str]
    instance_type_specifications: NotRequired[list[ReservationFleetInstanceSpecificationDict]]
    instance_requirements: NotRequired[InstanceRequirementsRequestDict]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    tenancy: NotRequired[TenancyVariantZqhcoaOrStr]
    total_target_capacity: int
    end_date: NotRequired[RFC3339DateTime]
    instance_match_criteria: NotRequired[InstanceMatchCriteriaAmazonElasticComputeCloudCapacityReservationFleetApiOrStr]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
