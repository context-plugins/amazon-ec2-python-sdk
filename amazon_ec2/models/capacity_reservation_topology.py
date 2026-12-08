from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CapacityReservationTopology(SdkBaseModel):
    capacity_reservation_id: Optional[str] = Field(default=UNSET, alias="CapacityReservationId")
    """The ID of the Capacity Reservation."""

    capacity_block_id: Optional[str] = Field(default=UNSET, alias="CapacityBlockId")
    """The ID of the Capacity Block. This parameter is only supported for UltraServer instances and identifies instances
    within the UltraServer domain."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The current state of the Capacity Reservation. For the list of possible states, see
    DescribeCapacityReservations."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the placement group that the Capacity Reservation is in."""

    network_nodes: Optional[list[str]] = Field(default=UNSET, alias="NetworkNodes")
    """The network nodes. The nodes are hashed based on your account. Capacity Reservations from different accounts
    running under the same server will return a different hashed list of strings. The value is null or empty if: The
    instance type is not supported. The Capacity Reservation is in a state other than active or pending."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone or Local Zone that the Capacity Reservation is in."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The name of the Availability Zone or Local Zone that the Capacity Reservation is in."""


class CapacityReservationTopologyDict(TypedDict):
    capacity_reservation_id: NotRequired[str]
    capacity_block_id: NotRequired[str]
    state: NotRequired[str]
    instance_type: NotRequired[str]
    group_name: NotRequired[str]
    network_nodes: NotRequired[list[str]]
    availability_zone_id: NotRequired[str]
    availability_zone: NotRequired[str]
