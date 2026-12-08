from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate_authentication_request import CertificateAuthenticationRequest, CertificateAuthenticationRequestDict
from .directory_service_authentication_request import (
    DirectoryServiceAuthenticationRequest,
    DirectoryServiceAuthenticationRequestDict,
)
from .enums.type_client_vpn_authentication_request import TypeClientVpnAuthenticationRequestOrStr
from .federated_authentication_request import FederatedAuthenticationRequest, FederatedAuthenticationRequestDict


class ClientVpnAuthenticationRequest(SdkBaseModel):
    type_: Optional[TypeClientVpnAuthenticationRequestOrStr] = Field(default=UNSET, alias="Type")
    """The type of client authentication to be used."""

    active_directory: Optional[DirectoryServiceAuthenticationRequest] = Field(default=UNSET, alias="ActiveDirectory")
    mutual_authentication: Optional[CertificateAuthenticationRequest] = Field(
        default=UNSET, alias="MutualAuthentication"
    )
    federated_authentication: Optional[FederatedAuthenticationRequest] = Field(
        default=UNSET, alias="FederatedAuthentication"
    )


class ClientVpnAuthenticationRequestDict(TypedDict):
    type_: NotRequired[TypeClientVpnAuthenticationRequestOrStr]
    active_directory: NotRequired[DirectoryServiceAuthenticationRequestDict]
    mutual_authentication: NotRequired[CertificateAuthenticationRequestDict]
    federated_authentication: NotRequired[FederatedAuthenticationRequestDict]
