from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.remove_field import RemoveFieldOrStr
from .enums.rule_action_variant_hsxsjk import RuleActionVariantHsxsjkOrStr
from .enums.traffic_direction_variant_adwutu import TrafficDirectionVariantAdwutuOrStr
from .traffic_mirror_port_range_request import TrafficMirrorPortRangeRequest, TrafficMirrorPortRangeRequestDict


class ActionModifyTrafficMirrorFilterRuleRequest(SdkBaseModel):
    action: Literal["ModifyTrafficMirrorFilterRule"] = Field(default="ModifyTrafficMirrorFilterRule", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    traffic_mirror_filter_rule_id: str = Field(alias="TrafficMirrorFilterRuleId")
    """The ID of the Traffic Mirror rule."""

    traffic_direction: Optional[TrafficDirectionVariantAdwutuOrStr] = Field(default=UNSET, alias="TrafficDirection")
    """The type of traffic to assign to the rule."""

    rule_number: Optional[int] = Field(default=UNSET, alias="RuleNumber")
    """The number of the Traffic Mirror rule. This number must be unique for each Traffic Mirror rule in a given
    direction. The rules are processed in ascending order by rule number."""

    rule_action: Optional[RuleActionVariantHsxsjkOrStr] = Field(default=UNSET, alias="RuleAction")
    """The action to assign to the rule."""

    destination_port_range: Optional[TrafficMirrorPortRangeRequest] = Field(default=UNSET, alias="DestinationPortRange")
    source_port_range: Optional[TrafficMirrorPortRangeRequest] = Field(default=UNSET, alias="SourcePortRange")
    protocol: Optional[int] = Field(default=UNSET, alias="Protocol")
    """The protocol, for example TCP, to assign to the Traffic Mirror rule."""

    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """The destination CIDR block to assign to the Traffic Mirror rule."""

    source_cidr_block: Optional[str] = Field(default=UNSET, alias="SourceCidrBlock")
    """The source CIDR block to assign to the Traffic Mirror rule."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description to assign to the Traffic Mirror rule."""

    remove_fields: Optional[list[RemoveFieldOrStr]] = Field(default=UNSET, alias="RemoveFields")
    """The properties that you want to remove from the Traffic Mirror filter rule. When you remove a property from a
    Traffic Mirror filter rule, the property is set to the default."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyTrafficMirrorFilterRuleRequestDict(TypedDict):
    action: Literal["ModifyTrafficMirrorFilterRule"]
    version: Literal["2016-11-15"]
    traffic_mirror_filter_rule_id: str
    traffic_direction: NotRequired[TrafficDirectionVariantAdwutuOrStr]
    rule_number: NotRequired[int]
    rule_action: NotRequired[RuleActionVariantHsxsjkOrStr]
    destination_port_range: NotRequired[TrafficMirrorPortRangeRequestDict]
    source_port_range: NotRequired[TrafficMirrorPortRangeRequestDict]
    protocol: NotRequired[int]
    destination_cidr_block: NotRequired[str]
    source_cidr_block: NotRequired[str]
    description: NotRequired[str]
    remove_fields: NotRequired[list[RemoveFieldOrStr]]
    dry_run: NotRequired[bool]
