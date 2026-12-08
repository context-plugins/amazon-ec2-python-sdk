from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CertificateAuthenticationRequest(SdkBaseModel):
    client_root_certificate_chain_arn: Optional[str] = Field(default=UNSET, alias="ClientRootCertificateChainArn")
    """The ARN of the client certificate. The certificate must be signed by a certificate authority (CA) and it must be
    provisioned in Certificate Manager (ACM)."""


class CertificateAuthenticationRequestDict(TypedDict):
    client_root_certificate_chain_arn: NotRequired[str]
