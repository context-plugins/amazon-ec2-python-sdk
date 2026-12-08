from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .verified_access_instance_logging_configuration import (
    VerifiedAccessInstanceLoggingConfiguration,
    VerifiedAccessInstanceLoggingConfigurationDict,
)


class ModifyVerifiedAccessInstanceLoggingConfigurationResult(SdkBaseModel):
    logging_configuration: Optional[VerifiedAccessInstanceLoggingConfiguration] = Field(
        default=UNSET, alias="LoggingConfiguration"
    )


class ModifyVerifiedAccessInstanceLoggingConfigurationResultDict(TypedDict):
    logging_configuration: NotRequired[VerifiedAccessInstanceLoggingConfigurationDict]
