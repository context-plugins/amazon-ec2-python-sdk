from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_certificate_revocation_list_status import (
    ClientCertificateRevocationListStatus,
    ClientCertificateRevocationListStatusDict,
)


class ExportClientVpnClientCertificateRevocationListResult(SdkBaseModel):
    certificate_revocation_list: Optional[str] = Field(default=UNSET, alias="CertificateRevocationList")
    """Information about the client certificate revocation list."""

    status: Optional[ClientCertificateRevocationListStatus] = Field(default=UNSET, alias="Status")


class ExportClientVpnClientCertificateRevocationListResultDict(TypedDict):
    certificate_revocation_list: NotRequired[str]
    status: NotRequired[ClientCertificateRevocationListStatusDict]
