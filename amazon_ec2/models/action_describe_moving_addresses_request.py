from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeMovingAddressesRequest(SdkBaseModel):
    action: Literal["DescribeMovingAddresses"] = Field(default="DescribeMovingAddresses", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    public_ips: Optional[list[str]] = Field(default=UNSET, alias="PublicIps")
    """One or more Elastic IP addresses."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. moving-status - The status of the Elastic IP address (MovingToVpc | RestoringToClassic)."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return for the request in a single page. The remaining results of the initial
    request can be seen by sending another request with the returned NextToken value. This value can be between 5 and
    1000; if MaxResults is given a value outside of this range, an error is returned. Default: If no value is provided,
    the default is 1000."""


class ActionDescribeMovingAddressesRequestDict(TypedDict):
    action: Literal["DescribeMovingAddresses"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    public_ips: NotRequired[list[str]]
    next_token: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
