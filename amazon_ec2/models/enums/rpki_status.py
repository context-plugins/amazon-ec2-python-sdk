from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RpkiStatus(str, Enum):
    """The RPKI validation status of the route. Possible values: valid - The route has a matching ROA that covers the
    prefix and origin ASN. invalid - The route has a ROA for the prefix, but the origin ASN or prefix length does not
    match. unknown - No ROA exists for the prefix, so RPKI validation cannot be performed."""

    VALID = "valid"
    INVALID = "invalid"
    UNKNOWN = "unknown"

    __str__ = str.__str__


RpkiStatusOrStr: TypeAlias = Annotated[RpkiStatus | str, open_enum_validator(RpkiStatus)]
