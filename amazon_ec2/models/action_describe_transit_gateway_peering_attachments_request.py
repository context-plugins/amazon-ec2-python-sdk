from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeTransitGatewayPeeringAttachmentsRequest(SdkBaseModel):
    action: Literal["DescribeTransitGatewayPeeringAttachments"] = Field(
        default="DescribeTransitGatewayPeeringAttachments", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_attachment_ids: Optional[list[str]] = Field(default=UNSET, alias="TransitGatewayAttachmentIds")
    """One or more IDs of the transit gateway peering attachments."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. The possible values are: transit-gateway-attachment-id - The ID of the transit gateway
    attachment. local-owner-id - The ID of your Amazon Web Services account. remote-owner-id - The ID of the Amazon Web
    Services account in the remote Region that owns the transit gateway. state - The state of the peering attachment.
    Valid values are available | deleted | deleting | failed | failing | initiatingRequest | modifying |
    pendingAcceptance | pending | rollingBack | rejected | rejecting). tag: - The key/value combination of a tag
    assigned to the resource. Use the tag key in the fil"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeTransitGatewayPeeringAttachmentsRequestDict(TypedDict):
    action: Literal["DescribeTransitGatewayPeeringAttachments"]
    version: Literal["2016-11-15"]
    transit_gateway_attachment_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
