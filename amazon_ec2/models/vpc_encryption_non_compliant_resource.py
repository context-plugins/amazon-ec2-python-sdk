from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VpcEncryptionNonCompliantResource(SdkBaseModel):
    id: Optional[str] = Field(default=UNSET, alias="Id")
    """The ID of the non-compliant resource."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The type of the non-compliant resource."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the non-compliant resource."""

    is_excludable: Optional[bool] = Field(default=UNSET, alias="IsExcludable")
    """Indicates whether the resource can be excluded from encryption enforcement."""


class VpcEncryptionNonCompliantResourceDict(TypedDict):
    id: NotRequired[str]
    type_: NotRequired[str]
    description: NotRequired[str]
    is_excludable: NotRequired[bool]
