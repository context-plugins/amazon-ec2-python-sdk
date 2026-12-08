from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateSecondarySubnetRequest(SdkBaseModel):
    action: Literal["CreateSecondarySubnet"] = Field(default="CreateSecondarySubnet", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensure Idempotency."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone for the secondary subnet. You cannot specify both AvailabilityZone and AvailabilityZoneId
    in the same request."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone for the secondary subnet. This option is preferred over AvailabilityZone as it
    provides a consistent identifier across Amazon Web Services accounts. You cannot specify both AvailabilityZone and
    AvailabilityZoneId in the same request."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipv4_cidr_block: str = Field(alias="Ipv4CidrBlock")
    """The IPv4 CIDR block for the secondary subnet. The CIDR block size must be between /12 and /28."""

    secondary_network_id: str = Field(alias="SecondaryNetworkId")
    """The ID of the secondary network in which to create the secondary subnet."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the secondary subnet."""


class ActionCreateSecondarySubnetRequestDict(TypedDict):
    action: Literal["CreateSecondarySubnet"]
    version: Literal["2016-11-15"]
    client_token: NotRequired[str]
    availability_zone: NotRequired[str]
    availability_zone_id: NotRequired[str]
    dry_run: NotRequired[bool]
    ipv4_cidr_block: str
    secondary_network_id: str
    tag_specifications: NotRequired[list[TagSpecificationDict]]
