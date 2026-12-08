from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VerifiedAccessEndpointTarget(SdkBaseModel):
    verified_access_endpoint_id: Optional[str] = Field(default=UNSET, alias="VerifiedAccessEndpointId")
    """The ID of the Verified Access endpoint."""

    verified_access_endpoint_target_ip_address: Optional[str] = Field(
        default=UNSET, alias="VerifiedAccessEndpointTargetIpAddress"
    )
    """The IP address of the target."""

    verified_access_endpoint_target_dns: Optional[str] = Field(default=UNSET, alias="VerifiedAccessEndpointTargetDns")
    """The DNS name of the target."""


class VerifiedAccessEndpointTargetDict(TypedDict):
    verified_access_endpoint_id: NotRequired[str]
    verified_access_endpoint_target_ip_address: NotRequired[str]
    verified_access_endpoint_target_dns: NotRequired[str]
