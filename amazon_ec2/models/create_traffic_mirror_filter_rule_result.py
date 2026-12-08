from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_mirror_filter_rule_amazon_elastic_compute_cloud_traffic_mirror_filter_rule_api import (
    TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApi,
    TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApiDict,
)


class CreateTrafficMirrorFilterRuleResult(SdkBaseModel):
    traffic_mirror_filter_rule: Optional[
        TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApi
    ] = Field(default=UNSET, alias="TrafficMirrorFilterRule")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see How to ensure idempotency."""


class CreateTrafficMirrorFilterRuleResultDict(TypedDict):
    traffic_mirror_filter_rule: NotRequired[
        TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApiDict
    ]
    client_token: NotRequired[str]
