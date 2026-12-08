from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_action_traffic_mirror_filter_rule import RuleActionTrafficMirrorFilterRuleOrStr
from .enums.traffic_direction_traffic_mirror_filter_rule import TrafficDirectionTrafficMirrorFilterRuleOrStr
from .tag_model import TagModel, TagModelDict
from .traffic_mirror_port_range import TrafficMirrorPortRange, TrafficMirrorPortRangeDict


class TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApi(SdkBaseModel):
    traffic_mirror_filter_rule_id: Optional[str] = Field(default=UNSET, alias="TrafficMirrorFilterRuleId")
    """The ID of the Traffic Mirror rule."""

    traffic_mirror_filter_id: Optional[str] = Field(default=UNSET, alias="TrafficMirrorFilterId")
    """The ID of the Traffic Mirror filter that the rule is associated with."""

    traffic_direction: Optional[TrafficDirectionTrafficMirrorFilterRuleOrStr] = Field(
        default=UNSET, alias="TrafficDirection"
    )
    """The traffic direction assigned to the Traffic Mirror rule."""

    rule_number: Optional[int] = Field(default=UNSET, alias="RuleNumber")
    """The rule number of the Traffic Mirror rule."""

    rule_action: Optional[RuleActionTrafficMirrorFilterRuleOrStr] = Field(default=UNSET, alias="RuleAction")
    """The action assigned to the Traffic Mirror rule."""

    protocol: Optional[int] = Field(default=UNSET, alias="Protocol")
    """The protocol assigned to the Traffic Mirror rule."""

    destination_port_range: Optional[TrafficMirrorPortRange] = Field(default=UNSET, alias="DestinationPortRange")
    source_port_range: Optional[TrafficMirrorPortRange] = Field(default=UNSET, alias="SourcePortRange")
    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """The destination CIDR block assigned to the Traffic Mirror rule."""

    source_cidr_block: Optional[str] = Field(default=UNSET, alias="SourceCidrBlock")
    """The source CIDR block assigned to the Traffic Mirror rule."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the Traffic Mirror rule."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Tags on Traffic Mirroring filter rules."""


class TrafficMirrorFilterRuleAmazonElasticComputeCloudTrafficMirrorFilterRuleApiDict(TypedDict):
    traffic_mirror_filter_rule_id: NotRequired[str]
    traffic_mirror_filter_id: NotRequired[str]
    traffic_direction: NotRequired[TrafficDirectionTrafficMirrorFilterRuleOrStr]
    rule_number: NotRequired[int]
    rule_action: NotRequired[RuleActionTrafficMirrorFilterRuleOrStr]
    protocol: NotRequired[int]
    destination_port_range: NotRequired[TrafficMirrorPortRangeDict]
    source_port_range: NotRequired[TrafficMirrorPortRangeDict]
    destination_cidr_block: NotRequired[str]
    source_cidr_block: NotRequired[str]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
