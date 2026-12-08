from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddNetworkService(str, Enum):
    AMAZON_DNS = "amazon-dns"

    __str__ = str.__str__


AddNetworkServiceOrStr: TypeAlias = Annotated[AddNetworkService | str, open_enum_validator(AddNetworkService)]
