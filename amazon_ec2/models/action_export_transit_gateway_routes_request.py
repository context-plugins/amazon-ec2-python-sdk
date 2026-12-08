from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionExportTransitGatewayRoutesRequest(SdkBaseModel):
    action: Literal["ExportTransitGatewayRoutes"] = Field(default="ExportTransitGatewayRoutes", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_route_table_id: str = Field(alias="TransitGatewayRouteTableId")
    """The ID of the route table."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. The possible values are: attachment.transit-gateway-attachment-id - The id of the transit
    gateway attachment. attachment.resource-id - The resource id of the transit gateway attachment.
    route-search.exact-match - The exact match of the specified filter. route-search.longest-prefix-match - The longest
    prefix that matches the route. route-search.subnet-of-match - The routes with a subnet that match the specified CIDR
    filter. route-search.supernet-of-match - The routes with a CIDR that encompass the CIDR filter. For example, if you
    have 10.0.1.0/29 and 10.0.1.0/31 routes in y"""

    s3_bucket: str = Field(alias="S3Bucket")
    """The name of the S3 bucket."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionExportTransitGatewayRoutesRequestDict(TypedDict):
    action: Literal["ExportTransitGatewayRoutes"]
    version: Literal["2016-11-15"]
    transit_gateway_route_table_id: str
    filters: NotRequired[list[FilterDict]]
    s3_bucket: str
    dry_run: NotRequired[bool]
