from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonElasticComputeCloudFleetApi(str, Enum):
    """The error code."""

    FLEET_ID_DOES_NOT_EXIST = "fleetIdDoesNotExist"
    FLEET_ID_MALFORMED = "fleetIdMalformed"
    FLEET_NOT_IN_DELETABLE_STATE = "fleetNotInDeletableState"
    UNEXPECTED_ERROR = "unexpectedError"

    __str__ = str.__str__


CodeAmazonElasticComputeCloudFleetApiOrStr: TypeAlias = Annotated[
    CodeAmazonElasticComputeCloudFleetApi | str, open_enum_validator(CodeAmazonElasticComputeCloudFleetApi)
]
