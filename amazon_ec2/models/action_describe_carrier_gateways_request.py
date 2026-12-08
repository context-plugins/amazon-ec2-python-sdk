from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeCarrierGatewaysRequest(SdkBaseModel):
    action: Literal["DescribeCarrierGateways"] = Field(default="DescribeCarrierGateways", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    carrier_gateway_ids: Optional[list[str]] = Field(default=UNSET, alias="CarrierGatewayIds")
    """One or more carrier gateway IDs."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. carrier-gateway-id - The ID of the carrier gateway. state - The state of the carrier gateway
    (pending | failed | available | deleting | deleted). owner-id - The Amazon Web Services account ID of the owner of
    the carrier gateway. tag: - The key/value combination of a tag assigned to the resource. Use the tag key in the
    filter name and the tag value as the filter value. For example, to find all resources that have a tag with the key
    Owner and the value TeamA, specify tag:Owner for the filter name and TeamA for the filter value. tag-key - The key
    of a tag assigned to the reso"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeCarrierGatewaysRequestDict(TypedDict):
    action: Literal["DescribeCarrierGateways"]
    version: Literal["2016-11-15"]
    carrier_gateway_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
