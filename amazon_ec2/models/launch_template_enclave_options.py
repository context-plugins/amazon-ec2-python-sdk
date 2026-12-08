from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchTemplateEnclaveOptions(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """If this parameter is set to true, the instance is enabled for Amazon Web Services Nitro Enclaves; otherwise, it
    is not enabled for Amazon Web Services Nitro Enclaves."""


class LaunchTemplateEnclaveOptionsDict(TypedDict):
    enabled: NotRequired[bool]
