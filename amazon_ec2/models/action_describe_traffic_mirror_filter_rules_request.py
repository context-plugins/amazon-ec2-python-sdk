from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeTrafficMirrorFilterRulesRequest(SdkBaseModel):
    action: Literal["DescribeTrafficMirrorFilterRules"] = Field(
        default="DescribeTrafficMirrorFilterRules", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    traffic_mirror_filter_rule_ids: Optional[list[str]] = Field(default=UNSET, alias="TrafficMirrorFilterRuleIds")
    """Traffic filter rule IDs."""

    traffic_mirror_filter_id: Optional[str] = Field(default=UNSET, alias="TrafficMirrorFilterId")
    """Traffic filter ID."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Traffic mirror filters. traffic-mirror-filter-rule-id: The ID of the Traffic Mirror rule.
    traffic-mirror-filter-id: The ID of the filter that this rule is associated with. rule-number: The number of the
    Traffic Mirror rule. rule-action: The action taken on the filtered traffic. Possible actions are accept and reject.
    traffic-direction: The traffic direction. Possible directions are ingress and egress. protocol: The protocol, for
    example UDP, assigned to the Traffic Mirror rule. source-cidr-block: The source CIDR block assigned to the Traffic
    Mirror rule. destination-cidr-block: The destination"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionDescribeTrafficMirrorFilterRulesRequestDict(TypedDict):
    action: Literal["DescribeTrafficMirrorFilterRules"]
    version: Literal["2016-11-15"]
    traffic_mirror_filter_rule_ids: NotRequired[list[str]]
    traffic_mirror_filter_id: NotRequired[str]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
