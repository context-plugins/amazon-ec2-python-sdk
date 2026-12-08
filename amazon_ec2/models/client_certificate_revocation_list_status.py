from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_client_certificate_revocation_list_status import CodeClientCertificateRevocationListStatusOrStr


class ClientCertificateRevocationListStatus(SdkBaseModel):
    code: Optional[CodeClientCertificateRevocationListStatusOrStr] = Field(default=UNSET, alias="Code")
    """The state of the client certificate revocation list."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message about the status of the client certificate revocation list, if applicable."""


class ClientCertificateRevocationListStatusDict(TypedDict):
    code: NotRequired[CodeClientCertificateRevocationListStatusOrStr]
    message: NotRequired[str]
