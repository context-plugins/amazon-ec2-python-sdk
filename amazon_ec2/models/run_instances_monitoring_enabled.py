from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class RunInstancesMonitoringEnabled(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Indicates whether detailed monitoring is enabled. Otherwise, basic monitoring is enabled."""


class RunInstancesMonitoringEnabledDict(TypedDict):
    enabled: bool
