from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_elastic_compute_cloud_operations_api import CodeAmazonElasticComputeCloudOperationsApiOrStr


class ClientVpnAuthorizationRuleStatus(SdkBaseModel):
    code: Optional[CodeAmazonElasticComputeCloudOperationsApiOrStr] = Field(default=UNSET, alias="Code")
    """The state of the authorization rule."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message about the status of the authorization rule, if applicable."""


class ClientVpnAuthorizationRuleStatusDict(TypedDict):
    code: NotRequired[CodeAmazonElasticComputeCloudOperationsApiOrStr]
    message: NotRequired[str]
