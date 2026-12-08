from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_ipam_prefix_list_resolver_rule import ResourceTypeIpamPrefixListResolverRuleOrStr
from .enums.rule_type import RuleTypeOrStr
from .ipam_prefix_list_resolver_rule_condition import (
    IpamPrefixListResolverRuleCondition,
    IpamPrefixListResolverRuleConditionDict,
)


class IpamPrefixListResolverRule(SdkBaseModel):
    rule_type: Optional[RuleTypeOrStr] = Field(default=UNSET, alias="RuleType")
    """The type of CIDR selection rule. Valid values include include for selecting CIDRs that match the conditions, and
    exclude for excluding CIDRs that match the conditions."""

    static_cidr: Optional[str] = Field(default=UNSET, alias="StaticCidr")
    """A fixed list of CIDRs that do not change (like a manual list replicated across Regions)."""

    ipam_scope_id: Optional[str] = Field(default=UNSET, alias="IpamScopeId")
    """The ID of the IPAM scope from which to select CIDRs. This determines whether to select from public or private IP
    address space."""

    resource_type: Optional[ResourceTypeIpamPrefixListResolverRuleOrStr] = Field(default=UNSET, alias="ResourceType")
    """For rules of type ipam-resource-cidr, this is the resource type."""

    conditions: Optional[list[IpamPrefixListResolverRuleCondition]] = Field(default=UNSET, alias="Conditions")
    """The conditions that determine which CIDRs are selected by this rule. Conditions specify criteria such as resource
    type, tags, account IDs, and Regions."""


class IpamPrefixListResolverRuleDict(TypedDict):
    rule_type: NotRequired[RuleTypeOrStr]
    static_cidr: NotRequired[str]
    ipam_scope_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeIpamPrefixListResolverRuleOrStr]
    conditions: NotRequired[list[IpamPrefixListResolverRuleConditionDict]]
