from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class HibernationOptionsRequest(SdkBaseModel):
    configured: Optional[bool] = Field(default=UNSET, alias="Configured")
    """Set to true to enable your instance for hibernation. For Spot Instances, if you set Configured to true, either
    omit the InstanceInterruptionBehavior parameter (for SpotMarketOptions ), or set it to hibernate. When Configured is
    true: If you omit InstanceInterruptionBehavior, it defaults to hibernate. If you set InstanceInterruptionBehavior to
    a value other than hibernate, you'll get an error. Default: false"""


class HibernationOptionsRequestDict(TypedDict):
    configured: NotRequired[bool]
