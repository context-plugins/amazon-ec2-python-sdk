from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeTransitGatewaysRequest(SdkBaseModel):
    action: Literal["DescribeTransitGateways"] = Field(default="DescribeTransitGateways", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_ids: Optional[list[str]] = Field(default=UNSET, alias="TransitGatewayIds")
    """The IDs of the transit gateways."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. The possible values are: options.propagation-default-route-table-id - The ID of the default
    propagation route table. options.amazon-side-asn - The private ASN for the Amazon side of a BGP session.
    options.association-default-route-table-id - The ID of the default association route table.
    options.auto-accept-shared-attachments - Indicates whether there is automatic acceptance of attachment requests
    (enable | disable). options.default-route-table-association - Indicates whether resource attachments are
    automatically associated with the default association route table (enable"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeTransitGatewaysRequestDict(TypedDict):
    action: Literal["DescribeTransitGateways"]
    version: Literal["2016-11-15"]
    transit_gateway_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
