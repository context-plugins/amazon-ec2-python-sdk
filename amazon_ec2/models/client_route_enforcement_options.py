from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ClientRouteEnforcementOptions(SdkBaseModel):
    enforced: Optional[bool] = Field(default=UNSET, alias="Enforced")
    """Enable or disable Client Route Enforcement. The state can either be true (enabled) or false (disabled). The
    default is false. Valid values: true | false Default value: false"""


class ClientRouteEnforcementOptionsDict(TypedDict):
    enforced: NotRequired[bool]
