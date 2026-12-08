from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.supported_strategy import SupportedStrategyOrStr


class PlacementGroupInfo(SdkBaseModel):
    supported_strategies: Optional[list[SupportedStrategyOrStr]] = Field(default=UNSET, alias="SupportedStrategies")
    """The supported placement group types."""


class PlacementGroupInfoDict(TypedDict):
    supported_strategies: NotRequired[list[SupportedStrategyOrStr]]
