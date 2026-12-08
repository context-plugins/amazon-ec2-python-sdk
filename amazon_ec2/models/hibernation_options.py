from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HibernationOptions(SdkBaseModel):
    configured: Optional[bool] = Field(default=UNSET, alias="Configured")
    """If true, your instance is enabled for hibernation; otherwise, it is not enabled for hibernation."""


class HibernationOptionsDict(TypedDict):
    configured: NotRequired[bool]
