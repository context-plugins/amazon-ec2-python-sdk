from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.address_family_amazon_elastic_compute_cloud_ipam_prefix_list_resolver_api import (
    AddressFamilyAmazonElasticComputeCloudIpamPrefixListResolverApiOrStr,
)
from .ipam_prefix_list_resolver_rule_request import (
    IpamPrefixListResolverRuleRequest,
    IpamPrefixListResolverRuleRequestDict,
)
from .tag_specification_amazon_elastic_compute_cloud_flow_log_api import (
    TagSpecificationAmazonElasticComputeCloudFlowLogApi,
    TagSpecificationAmazonElasticComputeCloudFlowLogApiDict,
)


class ActionCreateIpamPrefixListResolverRequest(SdkBaseModel):
    action: Literal["CreateIpamPrefixListResolver"] = Field(default="CreateIpamPrefixListResolver", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_id: str = Field(alias="IpamId")
    """The ID of the IPAM that will serve as the source of the IP address database for CIDR selection. The IPAM must be
    in the Advanced tier to use this feature."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the IPAM prefix list resolver to help you identify its purpose and configuration."""

    address_family: AddressFamilyAmazonElasticComputeCloudIpamPrefixListResolverApiOrStr = Field(alias="AddressFamily")
    """The address family for the IPAM prefix list resolver. Valid values are ipv4 and ipv6. You must create separate
    resolvers for IPv4 and IPv6 CIDRs as they cannot be mixed in the same resolver."""

    rules: Optional[list[IpamPrefixListResolverRuleRequest]] = Field(default=UNSET, alias="Rules")
    """The CIDR selection rules for the resolver. CIDR selection rules define the business logic for selecting CIDRs
    from IPAM. If a CIDR matches any of the rules, it will be included. If a rule has multiple conditions, the CIDR has
    to match every condition of that rule. You can create a prefix list resolver without any CIDR selection rules, but
    it will generate empty versions (containing no CIDRs) until you add rules."""

    tag_specifications: Optional[list[TagSpecificationAmazonElasticComputeCloudFlowLogApi]] = Field(
        default=UNSET, alias="TagSpecifications"
    )
    """The tags to apply to the IPAM prefix list resolver during creation. Tags help you organize and manage your Amazon
    Web Services resources."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""


class ActionCreateIpamPrefixListResolverRequestDict(TypedDict):
    action: Literal["CreateIpamPrefixListResolver"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_id: str
    description: NotRequired[str]
    address_family: AddressFamilyAmazonElasticComputeCloudIpamPrefixListResolverApiOrStr
    rules: NotRequired[list[IpamPrefixListResolverRuleRequestDict]]
    tag_specifications: NotRequired[list[TagSpecificationAmazonElasticComputeCloudFlowLogApiDict]]
    client_token: NotRequired[str]
