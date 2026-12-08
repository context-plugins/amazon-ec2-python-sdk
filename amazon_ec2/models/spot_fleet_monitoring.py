from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SpotFleetMonitoring(SdkBaseModel):
    enabled: Optional[bool] = Field(default=UNSET, alias="Enabled")
    """Enables monitoring for the instance. Default: false"""


class SpotFleetMonitoringDict(TypedDict):
    enabled: NotRequired[bool]
