from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DirectoryServiceAuthentication(SdkBaseModel):
    directory_id: Optional[str] = Field(default=UNSET, alias="DirectoryId")
    """The ID of the Active Directory used for authentication."""


class DirectoryServiceAuthenticationDict(TypedDict):
    directory_id: NotRequired[str]
