from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateVpnConcentratorRequest(SdkBaseModel):
    action: Literal["CreateVpnConcentrator"] = Field(default="CreateVpnConcentrator", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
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


class ActionCreateVpnConcentratorRequestDict(TypedDict):
    action: Literal["CreateVpnConcentrator"]
    version: Literal["2016-11-15"]
    type_: Literal["ipsec.1"]
    transit_gateway_id: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
