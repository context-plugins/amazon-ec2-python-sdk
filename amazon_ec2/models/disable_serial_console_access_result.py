from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableSerialConsoleAccessResult(SdkBaseModel):
    serial_console_access_enabled: Optional[bool] = Field(default=UNSET, alias="SerialConsoleAccessEnabled")
    """If true, access to the EC2 serial console of all instances is enabled for your account. If false, access to the
    EC2 serial console of all instances is disabled for your account."""


class DisableSerialConsoleAccessResultDict(TypedDict):
    serial_console_access_enabled: NotRequired[bool]
