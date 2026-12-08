from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .managed_prefix_list import ManagedPrefixList, ManagedPrefixListDict


class ModifyManagedPrefixListResult(SdkBaseModel):
    prefix_list: Optional[ManagedPrefixList] = Field(default=UNSET, alias="PrefixList")


class ModifyManagedPrefixListResultDict(TypedDict):
    prefix_list: NotRequired[ManagedPrefixListDict]
