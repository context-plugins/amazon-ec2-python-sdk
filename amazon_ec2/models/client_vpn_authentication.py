from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .certificate_authentication import CertificateAuthentication, CertificateAuthenticationDict
from .directory_service_authentication import DirectoryServiceAuthentication, DirectoryServiceAuthenticationDict
from .enums.type import TypeOrStr
from .federated_authentication import FederatedAuthentication, FederatedAuthenticationDict


class ClientVpnAuthentication(SdkBaseModel):
    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="Type")
    """The authentication type used."""

    active_directory: Optional[DirectoryServiceAuthentication] = Field(default=UNSET, alias="ActiveDirectory")
    mutual_authentication: Optional[CertificateAuthentication] = Field(default=UNSET, alias="MutualAuthentication")
    federated_authentication: Optional[FederatedAuthentication] = Field(default=UNSET, alias="FederatedAuthentication")


class ClientVpnAuthenticationDict(TypedDict):
    type_: NotRequired[TypeOrStr]
    active_directory: NotRequired[DirectoryServiceAuthenticationDict]
    mutual_authentication: NotRequired[CertificateAuthenticationDict]
    federated_authentication: NotRequired[FederatedAuthenticationDict]
