from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeTransitGatewayAttachmentsRequest(SdkBaseModel):
    action: Literal["DescribeTransitGatewayAttachments"] = Field(
        default="DescribeTransitGatewayAttachments", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_attachment_ids: Optional[list[str]] = Field(default=UNSET, alias="TransitGatewayAttachmentIds")
    """The IDs of the attachments."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. The possible values are: association.state - The state of the association (associating |
    associated | disassociating). association.transit-gateway-route-table-id - The ID of the route table for the transit
    gateway. resource-id - The ID of the resource. resource-owner-id - The ID of the Amazon Web Services account that
    owns the resource. resource-type - The resource type. Valid values are vpc | vpn | direct-connect-gateway | peering
    | connect. state - The state of the attachment. Valid values are available | deleted | deleting | failed | failing |
    initiatingRequest | modify"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeTransitGatewayAttachmentsRequestDict(TypedDict):
    action: Literal["DescribeTransitGatewayAttachments"]
    version: Literal["2016-11-15"]
    transit_gateway_attachment_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
