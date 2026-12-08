from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CertificateAuthentication(SdkBaseModel):
    client_root_certificate_chain: Optional[str] = Field(default=UNSET, alias="ClientRootCertificateChain")
    """The ARN of the client certificate."""


class CertificateAuthenticationDict(TypedDict):
    client_root_certificate_chain: NotRequired[str]
