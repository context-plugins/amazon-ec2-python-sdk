from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_mirror_filter_rule_amazon_elastic_compute_cloud_traffic_mirror_filter_rule_api import (
    TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApi,
    TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApiDict,
)


class ModifyTrafficMirrorFilterRuleResult(SdkBaseModel):
    traffic_mirror_filter_rule: Optional[
        TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApi
    ] = Field(default=UNSET, alias="TrafficMirrorFilterRule")


class ModifyTrafficMirrorFilterRuleResultDict(TypedDict):
    traffic_mirror_filter_rule: NotRequired[
        TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApiDict
    ]
