from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_rds import ResourceTypeRdsOrStr
from .ipam_policy_allocation_rule_request import IpamPolicyAllocationRuleRequest, IpamPolicyAllocationRuleRequestDict


class ActionModifyIpamPolicyAllocationRulesRequest(SdkBaseModel):
    action: Literal["ModifyIpamPolicyAllocationRules"] = Field(
        default="ModifyIpamPolicyAllocationRules", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_policy_id: str = Field(alias="IpamPolicyId")
    """The ID of the IPAM policy whose allocation rules you want to modify."""

    locale: str = Field(alias="Locale")
    """The locale for which to modify the allocation rules."""

    resource_type: ResourceTypeRdsOrStr = Field(alias="ResourceType")
    """The resource type for which to modify the allocation rules. The Amazon Web Services service or resource type that
    can use IP addresses through IPAM policies. Supported services and resource types include: Elastic IP addresses"""

    allocation_rules: Optional[list[IpamPolicyAllocationRuleRequest]] = Field(default=UNSET, alias="AllocationRules")
    """The new allocation rules to apply to the IPAM policy. Allocation rules are optional configurations within an IPAM
    policy that map Amazon Web Services resource types to specific IPAM pools. If no rules are defined, the resource
    types default to using Amazon-provided IP addresses."""


class ActionModifyIpamPolicyAllocationRulesRequestDict(TypedDict):
    action: Literal["ModifyIpamPolicyAllocationRules"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_policy_id: str
    locale: str
    resource_type: ResourceTypeRdsOrStr
    allocation_rules: NotRequired[list[IpamPolicyAllocationRuleRequestDict]]
