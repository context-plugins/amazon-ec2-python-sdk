from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImportClientVpnClientCertificateRevocationListResult(SdkBaseModel):
    return_: Optional[bool] = Field(default=UNSET, alias="Return")
    """Returns true if the request succeeds; otherwise, it returns an error."""


class ImportClientVpnClientCertificateRevocationListResultDict(TypedDict):
    return_: NotRequired[bool]
