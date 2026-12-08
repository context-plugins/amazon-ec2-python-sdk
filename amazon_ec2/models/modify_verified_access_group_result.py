from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_group import VerifiedAccessGroup, VerifiedAccessGroupDict


class ModifyVerifiedAccessGroupResult(SdkBaseModel):
    verified_access_group: Optional[VerifiedAccessGroup] = Field(default=UNSET, alias="VerifiedAccessGroup")


class ModifyVerifiedAccessGroupResultDict(TypedDict):
    verified_access_group: NotRequired[VerifiedAccessGroupDict]
