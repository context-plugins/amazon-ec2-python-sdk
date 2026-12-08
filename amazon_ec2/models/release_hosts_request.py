from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ReleaseHostsRequest(SdkBaseModel):
    host_ids: list[str] = Field(alias="HostIds")
    """The IDs of the Dedicated Hosts to release."""


class ReleaseHostsRequestDict(TypedDict):
    host_ids: list[str]
