from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClientRouteEnforcementResponseOptions(SdkBaseModel):
    enforced: Optional[bool] = Field(default=UNSET, alias="Enforced")
    """Status of the client route enforcement feature, indicating whether Client Route Enforcement is true (enabled) or
    false (disabled). Valid values: true | false Default value: false"""


class ClientRouteEnforcementResponseOptionsDict(TypedDict):
    enforced: NotRequired[bool]
