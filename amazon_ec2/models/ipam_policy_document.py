from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_ipam_policy_document import ResourceTypeIpamPolicyDocumentOrStr
from .ipam_policy_allocation_rule import IpamPolicyAllocationRule, IpamPolicyAllocationRuleDict


class IpamPolicyDocument(SdkBaseModel):
    ipam_policy_id: Optional[str] = Field(default=UNSET, alias="IpamPolicyId")
    """The ID of the IPAM policy."""

    locale: Optional[str] = Field(default=UNSET, alias="Locale")
    """The locale of the IPAM policy document."""

    resource_type: Optional[ResourceTypeIpamPolicyDocumentOrStr] = Field(default=UNSET, alias="ResourceType")
    """The resource type of the IPAM policy document. The Amazon Web Services service or resource type that can use IP
    addresses through IPAM policies. Supported services and resource types include: Elastic IP addresses"""

    allocation_rules: Optional[list[IpamPolicyAllocationRule]] = Field(default=UNSET, alias="AllocationRules")
    """The allocation rules in the IPAM policy document. Allocation rules are optional configurations within an IPAM
    policy that map Amazon Web Services resource types to specific IPAM pools. If no rules are defined, the resource
    types default to using Amazon-provided IP addresses."""


class IpamPolicyDocumentDict(TypedDict):
    ipam_policy_id: NotRequired[str]
    locale: NotRequired[str]
    resource_type: NotRequired[ResourceTypeIpamPolicyDocumentOrStr]
    allocation_rules: NotRequired[list[IpamPolicyAllocationRuleDict]]
