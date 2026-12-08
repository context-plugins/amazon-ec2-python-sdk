from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkService(str, Enum):
    AMAZON_DNS = "amazon-dns"

    __str__ = str.__str__


NetworkServiceOrStr: TypeAlias = Annotated[NetworkService | str, open_enum_validator(NetworkService)]
