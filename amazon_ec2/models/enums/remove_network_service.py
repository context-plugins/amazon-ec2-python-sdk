from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RemoveNetworkService(str, Enum):
    AMAZON_DNS = "amazon-dns"

    __str__ = str.__str__


RemoveNetworkServiceOrStr: TypeAlias = Annotated[RemoveNetworkService | str, open_enum_validator(RemoveNetworkService)]
