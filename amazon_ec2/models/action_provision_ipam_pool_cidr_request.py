from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.verification_method import VerificationMethodOrStr
from .ipam_cidr_authorization_context import IpamCidrAuthorizationContext, IpamCidrAuthorizationContextDict


class ActionProvisionIpamPoolCidrRequest(SdkBaseModel):
    action: Literal["ProvisionIpamPoolCidr"] = Field(default="ProvisionIpamPoolCidr", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_pool_id: str = Field(alias="IpamPoolId")
    """The ID of the IPAM pool to which you want to assign a CIDR."""

    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The CIDR you want to assign to the IPAM pool. Either "NetmaskLength" or "Cidr" is required. This value will be
    null if you specify "NetmaskLength" and will be filled in during the provisioning process."""

    cidr_authorization_context: Optional[IpamCidrAuthorizationContext] = Field(
        default=UNSET, alias="CidrAuthorizationContext"
    )
    netmask_length: Optional[int] = Field(default=UNSET, alias="NetmaskLength")
    """The netmask length of the CIDR you'd like to provision to a pool. Can be used for provisioning Amazon-provided
    IPv6 CIDRs to top-level pools and for provisioning CIDRs to pools with source pools. Cannot be used to provision
    BYOIP CIDRs to top-level pools. Either "NetmaskLength" or "Cidr" is required."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""

    verification_method: Optional[VerificationMethodOrStr] = Field(default=UNSET, alias="VerificationMethod")
    """The method for verifying control of a public IP address range. Defaults to remarks-x509 if not specified. This
    option only applies to IPv4 and IPv6 pools in the public scope."""

    ipam_external_resource_verification_token_id: Optional[str] = Field(
        default=UNSET, alias="IpamExternalResourceVerificationTokenId"
    )
    """Verification token ID. This option only applies to IPv4 and IPv6 pools in the public scope."""


class ActionProvisionIpamPoolCidrRequestDict(TypedDict):
    action: Literal["ProvisionIpamPoolCidr"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_pool_id: str
    cidr: NotRequired[str]
    cidr_authorization_context: NotRequired[IpamCidrAuthorizationContextDict]
    netmask_length: NotRequired[int]
    client_token: NotRequired[str]
    verification_method: NotRequired[VerificationMethodOrStr]
    ipam_external_resource_verification_token_id: NotRequired[str]
