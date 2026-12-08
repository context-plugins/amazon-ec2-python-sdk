from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ImageUsageResourceTypeOption(SdkBaseModel):
    option_name: Optional[str] = Field(default=UNSET, alias="OptionName")
    """The name of the option."""

    option_values: Optional[list[str]] = Field(default=UNSET, alias="OptionValues")
    """The number of launch template versions to check."""


class ImageUsageResourceTypeOptionDict(TypedDict):
    option_name: NotRequired[str]
    option_values: NotRequired[list[str]]
