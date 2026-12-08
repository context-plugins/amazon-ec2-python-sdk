from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_policy import IpamPolicy, IpamPolicyDict


class DeleteIpamPolicyResult(SdkBaseModel):
    ipam_policy: Optional[IpamPolicy] = Field(default=UNSET, alias="IpamPolicy")


class DeleteIpamPolicyResultDict(TypedDict):
    ipam_policy: NotRequired[IpamPolicyDict]
