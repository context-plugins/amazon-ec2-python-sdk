from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeByoipCidrsRequest(SdkBaseModel):
    action: Literal["DescribeByoipCidrs"] = Field(default="DescribeByoipCidrs", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    max_results: int = Field(alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionDescribeByoipCidrsRequestDict(TypedDict):
    action: Literal["DescribeByoipCidrs"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    max_results: int
    next_token: NotRequired[str]
