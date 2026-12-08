from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_route_origin_authorization_info import IpamRouteOriginAuthorizationInfo, IpamRouteOriginAuthorizationInfoDict


class GetIpamRouteOriginAuthorizationsResult(SdkBaseModel):
    ipam_route_origin_authorizations: Optional[list[IpamRouteOriginAuthorizationInfo]] = Field(
        default=UNSET, alias="IpamRouteOriginAuthorizations"
    )
    """The Route Origin Authorizations published to the RPKI."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""


class GetIpamRouteOriginAuthorizationsResultDict(TypedDict):
    ipam_route_origin_authorizations: NotRequired[list[IpamRouteOriginAuthorizationInfoDict]]
    next_token: NotRequired[str]
