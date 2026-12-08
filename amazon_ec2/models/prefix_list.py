from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PrefixList(SdkBaseModel):
    cidrs: Optional[list[str]] = Field(default=UNSET, alias="Cidrs")
    """The IP address range of the Amazon Web Services service."""

    prefix_list_id: Optional[str] = Field(default=UNSET, alias="PrefixListId")
    """The ID of the prefix."""

    prefix_list_name: Optional[str] = Field(default=UNSET, alias="PrefixListName")
    """The name of the prefix."""


class PrefixListDict(TypedDict):
    cidrs: NotRequired[list[str]]
    prefix_list_id: NotRequired[str]
    prefix_list_name: NotRequired[str]
