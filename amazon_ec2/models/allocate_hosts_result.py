from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AllocateHostsResult(SdkBaseModel):
    host_ids: Optional[list[str]] = Field(default=UNSET, alias="HostIds")
    """The ID of the allocated Dedicated Host. This is used to launch an instance onto a specific host."""


class AllocateHostsResultDict(TypedDict):
    host_ids: NotRequired[list[str]]
