from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserData(SdkBaseModel):
    data: Optional[str] = Field(default=UNSET, alias="Data")
    """The user data. If you are using an Amazon Web Services SDK or command line tool, Base64-encoding is performed for
    you, and you can load the text from a file. Otherwise, you must provide Base64-encoded text."""


class UserDataDict(TypedDict):
    data: NotRequired[str]
