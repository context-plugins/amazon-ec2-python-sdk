from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .creation_date_condition_request import CreationDateConditionRequest, CreationDateConditionRequestDict
from .deprecation_time_condition_request import DeprecationTimeConditionRequest, DeprecationTimeConditionRequestDict
from .image_watermark_filter_request import ImageWatermarkFilterRequest, ImageWatermarkFilterRequestDict
from .scan_result_condition_request import ScanResultConditionRequest, ScanResultConditionRequestDict


class ImageCriterionRequest(SdkBaseModel):
    image_providers: Optional[list[str]] = Field(default=UNSET, alias="ImageProviders")
    """The image providers whose images are allowed. Possible values: amazon: Allow AMIs created by Amazon or verified
    providers. aws-marketplace: Allow AMIs created by verified providers in the Amazon Web Services Marketplace.
    aws-backup-vault: Allow AMIs created by Amazon Web Services Backup. 12-digit account ID: Allow AMIs created by the
    specified accounts. One or more account IDs can be specified. none: Allow AMIs created by your own account only.
    When none is specified, no other values can be specified. Maximum: 200 values"""

    marketplace_product_codes: Optional[list[str]] = Field(default=UNSET, alias="MarketplaceProductCodes")
    """The Amazon Web Services Marketplace product codes for allowed images. Length: 1-25 characters Valid characters:
    Letters (A–Z, a–z) and numbers (0–9) Maximum: 50 values"""

    image_names: Optional[list[str]] = Field(default=UNSET, alias="ImageNames")
    """The names of allowed images. Names can include wildcards (? and *). Length: 1–128 characters. With ?, the minimum
    is 3 characters. Valid characters: Letters: A–Z, a–z Numbers: 0–9 Special characters: ( ) [ ] . / - ' @ _ * ? Spaces
    Maximum: 50 values"""

    deprecation_time_condition: Optional[DeprecationTimeConditionRequest] = Field(
        default=UNSET, alias="DeprecationTimeCondition"
    )
    creation_date_condition: Optional[CreationDateConditionRequest] = Field(
        default=UNSET, alias="CreationDateCondition"
    )
    image_watermarks: Optional[list[ImageWatermarkFilterRequest]] = Field(default=UNSET, alias="ImageWatermarks")
    """The watermark criteria that an AMI must match to be allowed. An AMI is allowed if it carries at least one
    watermark that satisfies an ImageWatermarkFilter. A watermark satisfies a filter when all specified fields in the
    ImageWatermarkFilter match the corresponding values on the watermark of the AMI. Maximum: 50 values"""

    scan_result_condition: Optional[ScanResultConditionRequest] = Field(default=UNSET, alias="ScanResultCondition")


class ImageCriterionRequestDict(TypedDict):
    image_providers: NotRequired[list[str]]
    marketplace_product_codes: NotRequired[list[str]]
    image_names: NotRequired[list[str]]
    deprecation_time_condition: NotRequired[DeprecationTimeConditionRequestDict]
    creation_date_condition: NotRequired[CreationDateConditionRequestDict]
    image_watermarks: NotRequired[list[ImageWatermarkFilterRequestDict]]
    scan_result_condition: NotRequired[ScanResultConditionRequestDict]
