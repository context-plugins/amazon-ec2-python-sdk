from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_ipam_discovery_failure_reason import CodeIpamDiscoveryFailureReasonOrStr


class IpamDiscoveryFailureReason(SdkBaseModel):
    code: Optional[CodeIpamDiscoveryFailureReasonOrStr] = Field(default=UNSET, alias="Code")
    """The discovery failure code. assume-role-failure - IPAM could not assume the Amazon Web Services IAM
    service-linked role. This could be because of any of the following: SLR has not been created yet and IPAM is still
    creating it. You have opted-out of the IPAM home Region. Account you are using as your IPAM account has been
    suspended. throttling-failure - IPAM account is already using the allotted transactions per second and IPAM is
    receiving a throttling error when assuming the Amazon Web Services IAM SLR. unauthorized-failure - Amazon Web
    Services account making the request is not authorized."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """The discovery failure message."""


class IpamDiscoveryFailureReasonDict(TypedDict):
    code: NotRequired[CodeIpamDiscoveryFailureReasonOrStr]
    message: NotRequired[str]
