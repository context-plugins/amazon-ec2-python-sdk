from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .analysis_component import AnalysisComponent, AnalysisComponentDict
from .rule_group_rule_options_pair import RuleGroupRuleOptionsPair, RuleGroupRuleOptionsPairDict
from .rule_group_type_pair import RuleGroupTypePair, RuleGroupTypePairDict
from .rule_option import RuleOption, RuleOptionDict


class AdditionalDetail(SdkBaseModel):
    additional_detail_type: Optional[str] = Field(default=UNSET, alias="AdditionalDetailType")
    """The additional detail code."""

    component: Optional[AnalysisComponent] = Field(default=UNSET, alias="Component")
    vpc_endpoint_service: Optional[AnalysisComponent] = Field(default=UNSET, alias="VpcEndpointService")
    rule_options: Optional[list[RuleOption]] = Field(default=UNSET, alias="RuleOptions")
    """The rule options."""

    rule_group_type_pairs: Optional[list[RuleGroupTypePair]] = Field(default=UNSET, alias="RuleGroupTypePairs")
    """The rule group type."""

    rule_group_rule_options_pairs: Optional[list[RuleGroupRuleOptionsPair]] = Field(
        default=UNSET, alias="RuleGroupRuleOptionsPairs"
    )
    """The rule options."""

    service_name: Optional[str] = Field(default=UNSET, alias="ServiceName")
    """The name of the VPC endpoint service."""

    load_balancers: Optional[list[AnalysisComponent]] = Field(default=UNSET, alias="LoadBalancers")
    """The load balancers."""


class AdditionalDetailDict(TypedDict):
    additional_detail_type: NotRequired[str]
    component: NotRequired[AnalysisComponentDict]
    vpc_endpoint_service: NotRequired[AnalysisComponentDict]
    rule_options: NotRequired[list[RuleOptionDict]]
    rule_group_type_pairs: NotRequired[list[RuleGroupTypePairDict]]
    rule_group_rule_options_pairs: NotRequired[list[RuleGroupRuleOptionsPairDict]]
    service_name: NotRequired[str]
    load_balancers: NotRequired[list[AnalysisComponentDict]]
