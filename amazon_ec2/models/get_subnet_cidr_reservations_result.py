from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subnet_cidr_reservation import SubnetCidrReservation, SubnetCidrReservationDict


class GetSubnetCidrReservationsResult(SdkBaseModel):
    subnet_ipv4_cidr_reservations: Optional[list[SubnetCidrReservation]] = Field(
        default=UNSET, alias="SubnetIpv4CidrReservations"
    )
    """Information about the IPv4 subnet CIDR reservations."""

    subnet_ipv6_cidr_reservations: Optional[list[SubnetCidrReservation]] = Field(
        default=UNSET, alias="SubnetIpv6CidrReservations"
    )
    """Information about the IPv6 subnet CIDR reservations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetSubnetCidrReservationsResultDict(TypedDict):
    subnet_ipv4_cidr_reservations: NotRequired[list[SubnetCidrReservationDict]]
    subnet_ipv6_cidr_reservations: NotRequired[list[SubnetCidrReservationDict]]
    next_token: NotRequired[str]
