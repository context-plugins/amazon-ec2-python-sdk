from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpamPolicyAllocationRuleRequest(SdkBaseModel):
    source_ipam_pool_id: Optional[str] = Field(default=UNSET, alias="SourceIpamPoolId")
    """The ID of the source IPAM pool for the requested allocation rule. An IPAM pool is a collection of IP addresses in
    IPAM that can be allocated to Amazon Web Services resources."""


class IpamPolicyAllocationRuleRequestDict(TypedDict):
    source_ipam_pool_id: NotRequired[str]
