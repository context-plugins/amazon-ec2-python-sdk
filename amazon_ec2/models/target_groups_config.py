from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .target_group import TargetGroup, TargetGroupDict


class TargetGroupsConfig(SdkBaseModel):
    target_groups: Optional[list[TargetGroup]] = Field(default=UNSET, alias="TargetGroups")
    """One or more target groups."""


class TargetGroupsConfigDict(TypedDict):
    target_groups: NotRequired[list[TargetGroupDict]]
