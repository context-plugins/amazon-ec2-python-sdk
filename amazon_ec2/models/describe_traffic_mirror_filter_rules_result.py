from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_mirror_filter_rule_amazon_elastic_compute_cloud_traffic_mirror_filter_rule_api import (
    TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApi,
    TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApiDict,
)


class DescribeTrafficMirrorFilterRulesResult(SdkBaseModel):
    traffic_mirror_filter_rules: Optional[
        list[TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApi]
    ] = Field(default=UNSET, alias="TrafficMirrorFilterRules")
    """Traffic mirror rules."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. The value is null when there are no more results to
    return."""


class DescribeTrafficMirrorFilterRulesResultDict(TypedDict):
    traffic_mirror_filter_rules: NotRequired[
        list[TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApiDict]
    ]
    next_token: NotRequired[str]
