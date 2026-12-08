from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchTemplateEnclaveOptionsRequest(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """To enable the instance for Amazon Web Services Nitro Enclaves, set this parameter to true."""


class LaunchTemplateEnclaveOptionsRequestDict(TypedDict):
    enabled: NotRequired[bool]
