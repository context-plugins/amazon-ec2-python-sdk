from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class LaunchTemplateHibernationOptions(SdkBaseModel):
    configured: Optional[bool] = Field(default=UNSET, alias="Configured")
    """If this parameter is set to true, the instance is enabled for hibernation; otherwise, it is not enabled for
    hibernation."""


class LaunchTemplateHibernationOptionsDict(TypedDict):
    configured: NotRequired[bool]
