from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_endpoint import VerifiedAccessEndpoint, VerifiedAccessEndpointDict


class DescribeVerifiedAccessEndpointsResult(SdkBaseModel):
    verified_access_endpoints: Optional[list[VerifiedAccessEndpoint]] = Field(
        default=UNSET, alias="VerifiedAccessEndpoints"
    )
    """Details about the Verified Access endpoints."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeVerifiedAccessEndpointsResultDict(TypedDict):
    verified_access_endpoints: NotRequired[list[VerifiedAccessEndpointDict]]
    next_token: NotRequired[str]
