from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_policy_document import IpamPolicyDocument, IpamPolicyDocumentDict


class GetIpamPolicyAllocationRulesResult(SdkBaseModel):
    ipam_policy_documents: Optional[list[IpamPolicyDocument]] = Field(default=UNSET, alias="IpamPolicyDocuments")
    """The IPAM policy documents containing the allocation rules. Allocation rules are optional configurations within an
    IPAM policy that map Amazon Web Services resource types to specific IPAM pools. If no rules are defined, the
    resource types default to using Amazon-provided IP addresses."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""


class GetIpamPolicyAllocationRulesResultDict(TypedDict):
    ipam_policy_documents: NotRequired[list[IpamPolicyDocumentDict]]
    next_token: NotRequired[str]
