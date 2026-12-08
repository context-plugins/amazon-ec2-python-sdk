from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .cloud_watch_log_options_specification import (
    CloudWatchLogOptionsSpecification,
    CloudWatchLogOptionsSpecificationDict,
)


class VpnTunnelLogOptionsSpecification(SdkBaseModel):
    cloud_watch_log_options: Optional[CloudWatchLogOptionsSpecification] = Field(
        default=UNSET, alias="CloudWatchLogOptions"
    )


class VpnTunnelLogOptionsSpecificationDict(TypedDict):
    cloud_watch_log_options: NotRequired[CloudWatchLogOptionsSpecificationDict]
