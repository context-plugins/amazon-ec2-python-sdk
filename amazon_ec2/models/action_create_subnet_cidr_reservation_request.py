from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.reservation_type_amazon_elastic_compute_cloud_subnet_cidr_reservation_api import (
    ReservationTypeAmazonElasticComputeCloudSubnetCidrReservationApiOrStr,
)
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateSubnetCidrReservationRequest(SdkBaseModel):
    action: Literal["CreateSubnetCidrReservation"] = Field(default="CreateSubnetCidrReservation", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    subnet_id: str = Field(alias="SubnetId")
    """The ID of the subnet."""

    cidr: str = Field(alias="Cidr")
    """The IPv4 or IPV6 CIDR range to reserve."""

    reservation_type: ReservationTypeAmazonElasticComputeCloudSubnetCidrReservationApiOrStr = Field(
        alias="ReservationType"
    )
    """The type of reservation. The reservation type determines how the reserved IP addresses are assigned to resources.
    prefix - Amazon Web Services assigns the reserved IP addresses to network interfaces. explicit - You assign the
    reserved IP addresses to network interfaces."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description to assign to the subnet CIDR reservation."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the subnet CIDR reservation."""


class ActionCreateSubnetCidrReservationRequestDict(TypedDict):
    action: Literal["CreateSubnetCidrReservation"]
    version: Literal["2016-11-15"]
    subnet_id: str
    cidr: str
    reservation_type: ReservationTypeAmazonElasticComputeCloudSubnetCidrReservationApiOrStr
    description: NotRequired[str]
    dry_run: NotRequired[bool]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
