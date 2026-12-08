from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_action_amazon_elastic_compute_cloud_traffic_mirror_filter_rule_api import (
    RuleActionAmazonElasticComputeCloudTrafficMirrorFilterRuleApiOrStr,
)
from .enums.traffic_direction_amazon_elastic_compute_cloud_traffic_mirror_filter_rule_api import (
    TrafficDirectionAmazonElasticComputeCloudTrafficMirrorFilterRuleApiOrStr,
)
from .tag_specification import TagSpecification, TagSpecificationDict
from .traffic_mirror_port_range_request import TrafficMirrorPortRangeRequest, TrafficMirrorPortRangeRequestDict


class ActionCreateTrafficMirrorFilterRuleRequest(SdkBaseModel):
    action: Literal["CreateTrafficMirrorFilterRule"] = Field(default="CreateTrafficMirrorFilterRule", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    traffic_mirror_filter_id: str = Field(alias="TrafficMirrorFilterId")
    """The ID of the filter that this rule is associated with."""

    traffic_direction: TrafficDirectionAmazonElasticComputeCloudTrafficMirrorFilterRuleApiOrStr = Field(
        alias="TrafficDirection"
    )
    """The type of traffic."""

    rule_number: int = Field(alias="RuleNumber")
    """The number of the Traffic Mirror rule. This number must be unique for each Traffic Mirror rule in a given
    direction. The rules are processed in ascending order by rule number."""

    rule_action: RuleActionAmazonElasticComputeCloudTrafficMirrorFilterRuleApiOrStr = Field(alias="RuleAction")
    """The action to take on the filtered traffic."""

    destination_port_range: Optional[TrafficMirrorPortRangeRequest] = Field(default=UNSET, alias="DestinationPortRange")
    source_port_range: Optional[TrafficMirrorPortRangeRequest] = Field(default=UNSET, alias="SourcePortRange")
    protocol: Optional[int] = Field(default=UNSET, alias="Protocol")
    """The protocol, for example UDP, to assign to the Traffic Mirror rule. For information about the protocol value,
    see Protocol Numbers on the Internet Assigned Numbers Authority (IANA) website."""

    destination_cidr_block: str = Field(alias="DestinationCidrBlock")
    """The destination CIDR block to assign to the Traffic Mirror rule."""

    source_cidr_block: str = Field(alias="SourceCidrBlock")
    """The source CIDR block to assign to the Traffic Mirror rule."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the Traffic Mirror rule."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see How to ensure idempotency."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """Traffic Mirroring tags specifications."""


class ActionCreateTrafficMirrorFilterRuleRequestDict(TypedDict):
    action: Literal["CreateTrafficMirrorFilterRule"]
    version: Literal["2016-11-15"]
    traffic_mirror_filter_id: str
    traffic_direction: TrafficDirectionAmazonElasticComputeCloudTrafficMirrorFilterRuleApiOrStr
    rule_number: int
    rule_action: RuleActionAmazonElasticComputeCloudTrafficMirrorFilterRuleApiOrStr
    destination_port_range: NotRequired[TrafficMirrorPortRangeRequestDict]
    source_port_range: NotRequired[TrafficMirrorPortRangeRequestDict]
    protocol: NotRequired[int]
    destination_cidr_block: str
    source_cidr_block: str
    description: NotRequired[str]
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
