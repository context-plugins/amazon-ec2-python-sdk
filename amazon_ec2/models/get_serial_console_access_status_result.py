from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.managed_by_get_serial_console_access_status_result import ManagedByGetSerialConsoleAccessStatusResultOrStr


class GetSerialConsoleAccessStatusResult(SdkBaseModel):
    serial_console_access_enabled: Optional[bool] = Field(default=UNSET, alias="SerialConsoleAccessEnabled")
    """If true, access to the EC2 serial console of all instances is enabled for your account. If false, access to the
    EC2 serial console of all instances is disabled for your account."""

    managed_by: Optional[ManagedByGetSerialConsoleAccessStatusResultOrStr] = Field(default=UNSET, alias="ManagedBy")
    """The entity that manages access to the serial console. Possible values include: account - Access is managed by the
    account. declarative-policy - Access is managed by a declarative policy and can't be modified by the account."""


class GetSerialConsoleAccessStatusResultDict(TypedDict):
    serial_console_access_enabled: NotRequired[bool]
    managed_by: NotRequired[ManagedByGetSerialConsoleAccessStatusResultOrStr]
