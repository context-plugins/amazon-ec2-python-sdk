from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonElasticComputeCloudSpotFleetRequestApi(str, Enum):
    """The error code."""

    FLEET_REQUEST_ID_DOES_NOT_EXIST = "fleetRequestIdDoesNotExist"
    FLEET_REQUEST_ID_MALFORMED = "fleetRequestIdMalformed"
    FLEET_REQUEST_NOT_IN_CANCELLABLE_STATE = "fleetRequestNotInCancellableState"
    UNEXPECTED_ERROR = "unexpectedError"

    __str__ = str.__str__


CodeAmazonElasticComputeCloudSpotFleetRequestApiOrStr: TypeAlias = Annotated[
    CodeAmazonElasticComputeCloudSpotFleetRequestApi | str,
    open_enum_validator(CodeAmazonElasticComputeCloudSpotFleetRequestApi),
]
