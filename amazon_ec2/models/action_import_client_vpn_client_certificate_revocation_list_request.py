from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionImportClientVpnClientCertificateRevocationListRequest(SdkBaseModel):
    action: Literal["ImportClientVpnClientCertificateRevocationList"] = Field(
        default="ImportClientVpnClientCertificateRevocationList", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint to which the client certificate revocation list applies."""

    certificate_revocation_list: str = Field(alias="CertificateRevocationList")
    """The client certificate revocation list file. For more information, see Generate a Client Certificate Revocation
    List in the Client VPN Administrator Guide."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionImportClientVpnClientCertificateRevocationListRequestDict(TypedDict):
    action: Literal["ImportClientVpnClientCertificateRevocationList"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_id: str
    certificate_revocation_list: str
    dry_run: NotRequired[bool]
