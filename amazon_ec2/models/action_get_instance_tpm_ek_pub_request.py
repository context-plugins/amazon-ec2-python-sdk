from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.key_format_amazon_elastic_compute_cloud_operations_api import (
    KeyFormatAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.key_type_amazon_elastic_compute_cloud_operations_api import (
    KeyTypeAmazonElasticComputeCloudOperationsApiOrStr,
)


class ActionGetInstanceTpmEkPubRequest(SdkBaseModel):
    action: Literal["GetInstanceTpmEkPub"] = Field(default="GetInstanceTpmEkPub", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance for which to get the public endorsement key."""

    key_type: KeyTypeAmazonElasticComputeCloudOperationsApiOrStr = Field(alias="KeyType")
    """The required public endorsement key type."""

    key_format: KeyFormatAmazonElasticComputeCloudOperationsApiOrStr = Field(alias="KeyFormat")
    """The required public endorsement key format. Specify der for a DER-encoded public key that is compatible with
    OpenSSL. Specify tpmt for a TPM 2.0 format that is compatible with tpm2-tools. The returned key is base64
    encoded."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Specify this parameter to verify whether the request will succeed, without actually making the request. If the
    request will succeed, the response is DryRunOperation. Otherwise, the response is UnauthorizedOperation."""


class ActionGetInstanceTpmEkPubRequestDict(TypedDict):
    action: Literal["GetInstanceTpmEkPub"]
    version: Literal["2016-11-15"]
    instance_id: str
    key_type: KeyTypeAmazonElasticComputeCloudOperationsApiOrStr
    key_format: KeyFormatAmazonElasticComputeCloudOperationsApiOrStr
    dry_run: NotRequired[bool]
