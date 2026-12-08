from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeSecurityGroupRulesRequest(SdkBaseModel):
    action: Literal["DescribeSecurityGroupRules"] = Field(default="DescribeSecurityGroupRules", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. group-id - The ID of the security group. security-group-rule-id - The ID of the security
    group rule. tag: - The key/value combination of a tag assigned to the resource. Use the tag key in the filter name
    and the tag value as the filter value. For example, to find all resources that have a tag with the key Owner and the
    value TeamA, specify tag:Owner for the filter name and TeamA for the filter value."""

    security_group_rule_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupRuleIds")
    """The IDs of the security group rules."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. This value can be between 5 and 1000. If this parameter is not specified, then all
    items are returned. For more information, see Pagination."""


class ActionDescribeSecurityGroupRulesRequestDict(TypedDict):
    action: Literal["DescribeSecurityGroupRules"]
    version: Literal["2016-11-15"]
    filters: NotRequired[list[FilterDict]]
    security_group_rule_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
