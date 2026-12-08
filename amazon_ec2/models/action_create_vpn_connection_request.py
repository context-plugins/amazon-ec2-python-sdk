from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict
from .vpn_connection_options_specification import (
    VpnConnectionOptionsSpecification,
    VpnConnectionOptionsSpecificationDict,
)


class ActionCreateVpnConnectionRequest(SdkBaseModel):
    action: Literal["CreateVpnConnection"] = Field(default="CreateVpnConnection", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    customer_gateway_id: str = Field(alias="CustomerGatewayId")
    """The ID of the customer gateway."""

    type_: str = Field(alias="Type")
    """The type of VPN connection (ipsec.1)."""

    vpn_gateway_id: Optional[str] = Field(default=UNSET, alias="VpnGatewayId")
    """The ID of the virtual private gateway. If you specify a virtual private gateway, you cannot specify a transit
    gateway."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway. If you specify a transit gateway, you cannot specify a virtual private gateway."""

    vpn_concentrator_id: Optional[str] = Field(default=UNSET, alias="VpnConcentratorId")
    """The ID of the VPN concentrator to associate with the VPN connection."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the VPN connection."""

    pre_shared_key_storage: Optional[str] = Field(default=UNSET, alias="PreSharedKeyStorage")
    """Specifies the storage mode for the pre-shared key (PSK). Valid values are Standard" (stored in the Site-to-Site
    VPN service) or SecretsManager (stored in Amazon Web Services Secrets Manager)."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    options: Optional[VpnConnectionOptionsSpecification] = Field(default=UNSET, alias="Options")


class ActionCreateVpnConnectionRequestDict(TypedDict):
    action: Literal["CreateVpnConnection"]
    version: Literal["2016-11-15"]
    customer_gateway_id: str
    type_: str
    vpn_gateway_id: NotRequired[str]
    transit_gateway_id: NotRequired[str]
    vpn_concentrator_id: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    pre_shared_key_storage: NotRequired[str]
    dry_run: NotRequired[bool]
    options: NotRequired[VpnConnectionOptionsSpecificationDict]
