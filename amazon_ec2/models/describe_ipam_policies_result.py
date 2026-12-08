from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_policy import IpamPolicy, IpamPolicyDict


class DescribeIpamPoliciesResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    ipam_policies: Optional[list[IpamPolicy]] = Field(default=UNSET, alias="IpamPolicies")
    """Information about the IPAM policies. An IPAM policy is a set of rules that define how public IPv4 addresses from
    IPAM pools are allocated to Amazon Web Services resources. Each rule maps an Amazon Web Services service to IPAM
    pools that the service will use to get IP addresses. A single policy can have multiple rules and be applied to
    multiple Amazon Web Services Regions. If the IPAM pool run out of addresses then the services fallback to
    Amazon-provided IP addresses. A policy can be applied to an individual Amazon Web Services account or an entity
    within Amazon Web Services Organizations."""


class DescribeIpamPoliciesResultDict(TypedDict):
    next_token: NotRequired[str]
    ipam_policies: NotRequired[list[IpamPolicyDict]]
