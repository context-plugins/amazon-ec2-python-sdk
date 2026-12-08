from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class CreateVpnConcentratorRequest(SdkBaseModel):
    type_: Literal["ipsec.1"] = Field(default="ipsec.1", alias="Type")
    """The type of VPN concentrator to create."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway to attach the VPN concentrator to."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the VPN concentrator during creation."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class CreateVpnConcentratorRequestDict(TypedDict):
    type_: Literal["ipsec.1"]
    transit_gateway_id: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
