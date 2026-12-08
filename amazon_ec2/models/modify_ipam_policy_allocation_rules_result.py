from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_policy_document import IpamPolicyDocument, IpamPolicyDocumentDict


class ModifyIpamPolicyAllocationRulesResult(SdkBaseModel):
    ipam_policy_document: Optional[IpamPolicyDocument] = Field(default=UNSET, alias="IpamPolicyDocument")


class ModifyIpamPolicyAllocationRulesResultDict(TypedDict):
    ipam_policy_document: NotRequired[IpamPolicyDocumentDict]
