from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnableIpamPolicyResult(SdkBaseModel):
    ipam_policy_id: Optional[str] = Field(default=UNSET, alias="IpamPolicyId")
    """The ID of the IPAM policy that was enabled."""


class EnableIpamPolicyResultDict(TypedDict):
    ipam_policy_id: NotRequired[str]
