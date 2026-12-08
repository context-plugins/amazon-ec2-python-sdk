from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeUnsuccessfulInstanceCreditSpecificationItemError(str, Enum):
    """The error code."""

    INVALID_INSTANCE_ID_MALFORMED = "InvalidInstanceID.Malformed"
    INVALID_INSTANCE_ID_NOT_FOUND = "InvalidInstanceID.NotFound"
    INCORRECT_INSTANCE_STATE = "IncorrectInstanceState"
    INSTANCE_CREDIT_SPECIFICATION_NOT_SUPPORTED = "InstanceCreditSpecification.NotSupported"

    __str__ = str.__str__


CodeUnsuccessfulInstanceCreditSpecificationItemErrorOrStr: TypeAlias = Annotated[
    CodeUnsuccessfulInstanceCreditSpecificationItemError | str,
    open_enum_validator(CodeUnsuccessfulInstanceCreditSpecificationItemError),
]
