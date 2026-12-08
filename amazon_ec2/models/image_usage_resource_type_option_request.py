from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageUsageResourceTypeOptionRequest(SdkBaseModel):
    option_name: Optional[str] = Field(default=UNSET, alias="OptionName")
    """The name of the option. Valid value: version-depth - The number of launch template versions to check."""

    option_values: Optional[list[str]] = Field(default=UNSET, alias="OptionValues")
    """A value for the specified option. Valid values: Integers between 1 and 10000 Default: 20"""


class ImageUsageResourceTypeOptionRequestDict(TypedDict):
    option_name: NotRequired[str]
    option_values: NotRequired[list[str]]
