from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.code_amazon_elastic_compute_cloud_client_vpn_target_network_api import (
    CodeAmazonElasticComputeCloudClientVpnTargetNetworkApiOrStr,
)


class AssociationStatus(SdkBaseModel):
    code: Optional[CodeAmazonElasticComputeCloudClientVpnTargetNetworkApiOrStr] = Field(default=UNSET, alias="Code")
    """The state of the target network association."""

    message: Optional[str] = Field(default=UNSET, alias="Message")
    """A message about the status of the target network association, if applicable."""


class AssociationStatusDict(TypedDict):
    code: NotRequired[CodeAmazonElasticComputeCloudClientVpnTargetNetworkApiOrStr]
    message: NotRequired[str]
