from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_log_options import CloudWatchLogOptions, CloudWatchLogOptionsDict


class VpnTunnelLogOptions(SdkBaseModel):
    cloud_watch_log_options: Optional[CloudWatchLogOptions] = Field(default=UNSET, alias="CloudWatchLogOptions")


class VpnTunnelLogOptionsDict(TypedDict):
    cloud_watch_log_options: NotRequired[CloudWatchLogOptionsDict]
