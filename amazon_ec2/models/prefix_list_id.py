from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PrefixListId(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the security group rule that references this prefix list ID. Constraints: Up to 255 characters
    in length. Allowed characters are a-z, A-Z, 0-9, spaces, and ._-:/()#,@[]+=;{}!$*"""

    prefix_list_id: Optional[str] = Field(default=UNSET, alias="PrefixListId")
    """The ID of the prefix."""


class PrefixListIdDict(TypedDict):
    description: NotRequired[str]
    prefix_list_id: NotRequired[str]
