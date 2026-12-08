from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionReleaseHostsRequest(SdkBaseModel):
    action: Literal["ReleaseHosts"] = Field(default="ReleaseHosts", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    host_ids: list[str] = Field(alias="HostIds")
    """The IDs of the Dedicated Hosts to release."""


class ActionReleaseHostsRequestDict(TypedDict):
    action: Literal["ReleaseHosts"]
    version: Literal["2016-11-15"]
    host_ids: list[str]
