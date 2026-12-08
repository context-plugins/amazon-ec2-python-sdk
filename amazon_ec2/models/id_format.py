from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class IdFormat(SdkBaseModel):
    deadline: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Deadline")
    """The date in UTC at which you are permanently switched over to using longer IDs. If a deadline is not yet
    available for this resource type, this field is not returned."""

    resource: Optional[str] = Field(default=UNSET, alias="Resource")
    """The type of resource."""

    use_long_ids: Optional[bool] = Field(default=UNSET, alias="UseLongIds")
    """Indicates whether longer IDs (17-character IDs) are enabled for the resource."""


class IdFormatDict(TypedDict):
    deadline: NotRequired[RFC3339DateTime]
    resource: NotRequired[str]
    use_long_ids: NotRequired[bool]
