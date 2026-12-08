from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PayerResponsibility(str, Enum):
    """The payer responsibility."""

    SERVICE_OWNER = "ServiceOwner"

    __str__ = str.__str__


PayerResponsibilityOrStr: TypeAlias = Annotated[PayerResponsibility | str, open_enum_validator(PayerResponsibility)]
