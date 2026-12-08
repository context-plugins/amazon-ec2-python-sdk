from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchTemplateHibernationOptionsRequest(SdkBaseModel):
    configured: Optional[bool] = Field(default=UNSET, alias="Configured")
    """If you set this parameter to true, the instance is enabled for hibernation. Default: false"""


class LaunchTemplateHibernationOptionsRequestDict(TypedDict):
    configured: NotRequired[bool]
