from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeAmazonElasticComputeCloudLaunchTemplateVersionApi(str, Enum):
    """The error code."""

    LAUNCH_TEMPLATE_ID_DOES_NOT_EXIST = "launchTemplateIdDoesNotExist"
    LAUNCH_TEMPLATE_ID_MALFORMED = "launchTemplateIdMalformed"
    LAUNCH_TEMPLATE_NAME_DOES_NOT_EXIST = "launchTemplateNameDoesNotExist"
    LAUNCH_TEMPLATE_NAME_MALFORMED = "launchTemplateNameMalformed"
    LAUNCH_TEMPLATE_VERSION_DOES_NOT_EXIST = "launchTemplateVersionDoesNotExist"
    UNEXPECTED_ERROR = "unexpectedError"

    __str__ = str.__str__


CodeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr: TypeAlias = Annotated[
    CodeAmazonElasticComputeCloudLaunchTemplateVersionApi | str,
    open_enum_validator(CodeAmazonElasticComputeCloudLaunchTemplateVersionApi),
]
