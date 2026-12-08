from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetAssociatedIpv6PoolCidrsRequest(SdkBaseModel):
    action: Literal["GetAssociatedIpv6PoolCidrs"] = Field(default="GetAssociatedIpv6PoolCidrs", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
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


class ActionGetAssociatedIpv6PoolCidrsRequestDict(TypedDict):
    action: Literal["GetAssociatedIpv6PoolCidrs"]
    version: Literal["2016-11-15"]
    pool_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
