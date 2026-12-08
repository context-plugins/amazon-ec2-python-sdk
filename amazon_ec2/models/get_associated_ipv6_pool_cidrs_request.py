from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetAssociatedIpv6PoolCidrsRequest(SdkBaseModel):
    pool_id: str = Field(alias="PoolId")
    """The ID of the IPv6 address pool."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class GetAssociatedIpv6PoolCidrsRequestDict(TypedDict):
    pool_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
