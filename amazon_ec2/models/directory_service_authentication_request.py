from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DirectoryServiceAuthenticationRequest(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The ID of the Active Directory to be used for authentication."""


class DirectoryServiceAuthenticationRequestDict(TypedDict):
    directory_id: NotRequired[str]
