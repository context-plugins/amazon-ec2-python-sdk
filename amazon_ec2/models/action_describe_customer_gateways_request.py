from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeCustomerGatewaysRequest(SdkBaseModel):
    action: Literal["DescribeCustomerGateways"] = Field(default="DescribeCustomerGateways", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    customer_gateway_ids: Optional[list[str]] = Field(default=UNSET, alias="CustomerGatewayIds")
    """One or more customer gateway IDs. Default: Describes all your customer gateways."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. bgp-asn - The customer gateway's Border Gateway Protocol (BGP) Autonomous System Number
    (ASN). customer-gateway-id - The ID of the customer gateway. ip-address - The IP address of the customer gateway
    device's external interface. state - The state of the customer gateway (pending | available | deleting | deleted).
    type - The type of customer gateway. Currently, the only supported type is ipsec.1. tag: - The key/value combination
    of a tag assigned to the resource. Use the tag key in the filter name and the tag value as the filter value. For
    example, to find all resources th"""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeCustomerGatewaysRequestDict(TypedDict):
    action: Literal["DescribeCustomerGateways"]
    version: Literal["2016-11-15"]
    customer_gateway_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
