from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asn_authorization_context import AsnAuthorizationContext, AsnAuthorizationContextDict


class ActionProvisionIpamByoasnRequest(SdkBaseModel):
    action: Literal["ProvisionIpamByoasn"] = Field(default="ProvisionIpamByoasn", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_id: str = Field(alias="IpamId")
    """An IPAM ID."""

    asn: str = Field(alias="Asn")
    """A public 2-byte or 4-byte ASN."""

    asn_authorization_context: AsnAuthorizationContext = Field(alias="AsnAuthorizationContext")


class ActionProvisionIpamByoasnRequestDict(TypedDict):
    action: Literal["ProvisionIpamByoasn"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_id: str
    asn: str
    asn_authorization_context: AsnAuthorizationContextDict
