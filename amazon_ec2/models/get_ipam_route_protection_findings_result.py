from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_route_protection_finding import IpamRouteProtectionFinding, IpamRouteProtectionFindingDict


class GetIpamRouteProtectionFindingsResult(SdkBaseModel):
    ipam_id: Optional[str] = Field(default=UNSET, alias="IpamId")
    """The ID of the IPAM."""

    route_protection_findings: Optional[list[IpamRouteProtectionFinding]] = Field(
        default=UNSET, alias="RouteProtectionFindings"
    )
    """The route protection findings."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""


class GetIpamRouteProtectionFindingsResultDict(TypedDict):
    ipam_id: NotRequired[str]
    route_protection_findings: NotRequired[list[IpamRouteProtectionFindingDict]]
    next_token: NotRequired[str]
