from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_external_resource_verification_token import (
    IpamExternalResourceVerificationToken,
    IpamExternalResourceVerificationTokenDict,
)


class DeleteIpamExternalResourceVerificationTokenResult(SdkBaseModel):
    ipam_external_resource_verification_token: Optional[IpamExternalResourceVerificationToken] = Field(
        default=UNSET, alias="IpamExternalResourceVerificationToken"
    )


class DeleteIpamExternalResourceVerificationTokenResultDict(TypedDict):
    ipam_external_resource_verification_token: NotRequired[IpamExternalResourceVerificationTokenDict]
