from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.option_name import OptionNameOrStr


class ResourceTypeOption(SdkBaseModel):
    option_name: Optional[OptionNameOrStr] = Field(default=UNSET, alias="OptionName")
    """The name of the option. For ec2:Instance: Specify state-name - The current state of the EC2 instance. For
    ec2:LaunchTemplate: Specify version-depth - The number of launch template versions to check, starting from the most
    recent version."""

    option_values: Optional[list[str]] = Field(default=UNSET, alias="OptionValues")
    """A value for the specified option. For state-name: Valid values: pending | running | shutting-down | terminated |
    stopping | stopped Default: All states For version-depth: Valid values: Integers between 1 and 10000 Default: 10"""


class ResourceTypeOptionDict(TypedDict):
    option_name: NotRequired[OptionNameOrStr]
    option_values: NotRequired[list[str]]
