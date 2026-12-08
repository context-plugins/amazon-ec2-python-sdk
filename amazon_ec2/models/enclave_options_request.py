from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnclaveOptionsRequest(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """To enable the instance for Amazon Web Services Nitro Enclaves, set this parameter to true."""


class EnclaveOptionsRequestDict(TypedDict):
    enabled: NotRequired[bool]
