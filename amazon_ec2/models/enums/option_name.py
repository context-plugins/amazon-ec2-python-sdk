from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptionName(str, Enum):
    """The name of the option. For ec2:Instance: Specify state-name - The current state of the EC2 instance. For
    ec2:LaunchTemplate: Specify version-depth - The number of launch template versions to check, starting from the most
    recent version."""

    STATE_NAME = "state-name"
    VERSION_DEPTH = "version-depth"

    __str__ = str.__str__


OptionNameOrStr: TypeAlias = Annotated[OptionName | str, open_enum_validator(OptionName)]
