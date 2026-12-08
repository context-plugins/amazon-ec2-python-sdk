from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVpnGatewaysRequest(SdkBaseModel):
    action: Literal["DescribeVpnGateways"] = Field(default="DescribeVpnGateways", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. amazon-side-asn - The Autonomous System Number (ASN) for the Amazon side of the gateway.
    attachment.state - The current state of the attachment between the gateway and the VPC (attaching | attached |
    detaching | detached). attachment.vpc-id - The ID of an attached VPC. availability-zone - The Availability Zone for
    the virtual private gateway (if applicable). state - The state of the virtual private gateway (pending | available |
    deleting | deleted). tag: - The key/value combination of a tag assigned to the resource. Use the tag key in the
    filter name and the tag value as t"""

    vpn_gateway_ids: Optional[list[str]] = Field(default=UNSET, alias="VpnGatewayIds")
    """One or more virtual private gateway IDs. Default: Describes all your virtual private gateways."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeVpnGatewaysRequestDict(TypedDict):
    action: Literal["DescribeVpnGateways"]
    version: Literal["2016-11-15"]
    filters: NotRequired[list[FilterDict]]
    vpn_gateway_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
