from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeIpamInternetRegistryAssociationsRequest(SdkBaseModel):
    action: Literal["DescribeIpamInternetRegistryAssociations"] = Field(
        default="DescribeIpamInternetRegistryAssociations", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_internet_registry_association_ids: Optional[list[str]] = Field(
        default=UNSET, alias="IpamInternetRegistryAssociationIds"
    )
    """The IDs of the internet registry associations to describe."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. If not specified, all available results are returned.
    To retrieve the remaining results, make another call with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters to apply to the results."""


class ActionDescribeIpamInternetRegistryAssociationsRequestDict(TypedDict):
    action: Literal["DescribeIpamInternetRegistryAssociations"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_internet_registry_association_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
