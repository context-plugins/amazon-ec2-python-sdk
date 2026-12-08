from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_group import VerifiedAccessGroup, VerifiedAccessGroupDict


class DeleteVerifiedAccessGroupResult(SdkBaseModel):
    verified_access_group: Optional[VerifiedAccessGroup] = Field(default=UNSET, alias="VerifiedAccessGroup")


class DeleteVerifiedAccessGroupResultDict(TypedDict):
    verified_access_group: NotRequired[VerifiedAccessGroupDict]
