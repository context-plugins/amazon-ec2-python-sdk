from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_ipam_pool_cidr_failure_reason import CodeIpamPoolCidrFailureReasonOrStr


class IpamPoolCidrFailureReason(SdkBaseModel):
    code: Optional[CodeIpamPoolCidrFailureReasonOrStr] = Field(default=UNSET, alias="Code")
    """An error code related to why an IPAM pool CIDR failed to be provisioned."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message related to why an IPAM pool CIDR failed to be provisioned."""


class IpamPoolCidrFailureReasonDict(TypedDict):
    code: NotRequired[CodeIpamPoolCidrFailureReasonOrStr]
    message: NotRequired[str]
