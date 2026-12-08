from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_instance import VerifiedAccessInstance, VerifiedAccessInstanceDict


class CreateVerifiedAccessInstanceResult(SdkBaseModel):
    verified_access_instance: Optional[VerifiedAccessInstance] = Field(default=UNSET, alias="VerifiedAccessInstance")


class CreateVerifiedAccessInstanceResultDict(TypedDict):
    verified_access_instance: NotRequired[VerifiedAccessInstanceDict]
