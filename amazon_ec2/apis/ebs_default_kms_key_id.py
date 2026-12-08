from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    RawClient,
    RawError,
    RequestOptionsOrDict,
    SecuredRawResponse,
    async_empty_response,
    empty_response,
    form_body,
    param,
    raw_error_response,
    unwrap,
)
from ..models.action_get_ebs_default_kms_key_id_request import (
    ActionGetEbsDefaultKmsKeyIdRequest,
    ActionGetEbsDefaultKmsKeyIdRequestDict,
)
from ..models.action_modify_ebs_default_kms_key_id_request import (
    ActionModifyEbsDefaultKmsKeyIdRequest,
    ActionModifyEbsDefaultKmsKeyIdRequestDict,
)
from ..models.action_reset_ebs_default_kms_key_id_request import (
    ActionResetEbsDefaultKmsKeyIdRequest,
    ActionResetEbsDefaultKmsKeyIdRequestDict,
)
from ..server.server import Server


class EbsDefaultKmsKeyId:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EbsDefaultKmsKeyIdWithRawResponse(client, server, auth)

    def get_ebs_default_kms_key_id(
        self,
        body: ActionGetEbsDefaultKmsKeyIdRequest | ActionGetEbsDefaultKmsKeyIdRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the default KMS key for EBS encryption by default for your account in this Region. For more
        information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_ebs_default_kms_key_id(body, request_options=request_options))

    def modify_ebs_default_kms_key_id(
        self,
        body: ActionModifyEbsDefaultKmsKeyIdRequest | ActionModifyEbsDefaultKmsKeyIdRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the default KMS key for EBS encryption by default for your account in this Region. Amazon Web
        Services creates a unique Amazon Web Services managed KMS key in each Region for use with encryption by default.
        If you change the default KMS key to a symmetric customer managed KMS key, it is used instead of the Amazon Web
        Services managed KMS key. Amazon EBS does not support asymmetric KMS keys. If you delete or disable the customer
        managed KMS key that you specified for use with encryption by default, your instances will fail to launch. For
        more information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_ebs_default_kms_key_id(body, request_options=request_options))

    def reset_ebs_default_kms_key_id(
        self,
        body: ActionResetEbsDefaultKmsKeyIdRequest | ActionResetEbsDefaultKmsKeyIdRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Resets the default KMS key for EBS encryption for your account in this Region to the Amazon Web Services
        managed KMS key for EBS. After resetting the default KMS key to the Amazon Web Services managed KMS key, you can
        continue to encrypt by a customer managed KMS key by specifying it when you create the volume. For more
        information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reset_ebs_default_kms_key_id(body, request_options=request_options))

    @property
    def with_raw_response(self) -> EbsDefaultKmsKeyIdWithRawResponse:
        return self._with_raw_response


class AsyncEbsDefaultKmsKeyId:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEbsDefaultKmsKeyIdWithRawResponse(client, server, auth)

    async def get_ebs_default_kms_key_id(
        self,
        body: ActionGetEbsDefaultKmsKeyIdRequest | ActionGetEbsDefaultKmsKeyIdRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the default KMS key for EBS encryption by default for your account in this Region. For more
        information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.get_ebs_default_kms_key_id(body, request_options=request_options))

    async def modify_ebs_default_kms_key_id(
        self,
        body: ActionModifyEbsDefaultKmsKeyIdRequest | ActionModifyEbsDefaultKmsKeyIdRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Changes the default KMS key for EBS encryption by default for your account in this Region. Amazon Web
        Services creates a unique Amazon Web Services managed KMS key in each Region for use with encryption by default.
        If you change the default KMS key to a symmetric customer managed KMS key, it is used instead of the Amazon Web
        Services managed KMS key. Amazon EBS does not support asymmetric KMS keys. If you delete or disable the customer
        managed KMS key that you specified for use with encryption by default, your instances will fail to launch. For
        more information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.modify_ebs_default_kms_key_id(body, request_options=request_options)
        )

    async def reset_ebs_default_kms_key_id(
        self,
        body: ActionResetEbsDefaultKmsKeyIdRequest | ActionResetEbsDefaultKmsKeyIdRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Resets the default KMS key for EBS encryption for your account in this Region to the Amazon Web Services
        managed KMS key for EBS. After resetting the default KMS key to the Amazon Web Services managed KMS key, you can
        continue to encrypt by a customer managed KMS key by specifying it when you create the volume. For more
        information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reset_ebs_default_kms_key_id(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncEbsDefaultKmsKeyIdWithRawResponse:
        return self._with_raw_response


class EbsDefaultKmsKeyIdWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def get_ebs_default_kms_key_id(
        self,
        body: ActionGetEbsDefaultKmsKeyIdRequest | ActionGetEbsDefaultKmsKeyIdRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the default KMS key for EBS encryption by default for your account in this Region. For more
        information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetEbsDefaultKmsKeyId"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetEbsDefaultKmsKeyIdRequest | ActionGetEbsDefaultKmsKeyIdRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_ebs_default_kms_key_id(
        self,
        body: ActionModifyEbsDefaultKmsKeyIdRequest | ActionModifyEbsDefaultKmsKeyIdRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Changes the default KMS key for EBS encryption by default for your account in this Region. Amazon Web
        Services creates a unique Amazon Web Services managed KMS key in each Region for use with encryption by default.
        If you change the default KMS key to a symmetric customer managed KMS key, it is used instead of the Amazon Web
        Services managed KMS key. Amazon EBS does not support asymmetric KMS keys. If you delete or disable the customer
        managed KMS key that you specified for use with encryption by default, your instances will fail to launch. For
        more information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyEbsDefaultKmsKeyId"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyEbsDefaultKmsKeyIdRequest | ActionModifyEbsDefaultKmsKeyIdRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def reset_ebs_default_kms_key_id(
        self,
        body: ActionResetEbsDefaultKmsKeyIdRequest | ActionResetEbsDefaultKmsKeyIdRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Resets the default KMS key for EBS encryption for your account in this Region to the Amazon Web Services
        managed KMS key for EBS. After resetting the default KMS key to the Amazon Web Services managed KMS key, you can
        continue to encrypt by a customer managed KMS key by specifying it when you create the volume. For more
        information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetEbsDefaultKmsKeyId"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetEbsDefaultKmsKeyIdRequest | ActionResetEbsDefaultKmsKeyIdRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncEbsDefaultKmsKeyIdWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def get_ebs_default_kms_key_id(
        self,
        body: ActionGetEbsDefaultKmsKeyIdRequest | ActionGetEbsDefaultKmsKeyIdRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the default KMS key for EBS encryption by default for your account in this Region. For more
        information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetEbsDefaultKmsKeyId"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetEbsDefaultKmsKeyIdRequest | ActionGetEbsDefaultKmsKeyIdRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_ebs_default_kms_key_id(
        self,
        body: ActionModifyEbsDefaultKmsKeyIdRequest | ActionModifyEbsDefaultKmsKeyIdRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Changes the default KMS key for EBS encryption by default for your account in this Region. Amazon Web
        Services creates a unique Amazon Web Services managed KMS key in each Region for use with encryption by default.
        If you change the default KMS key to a symmetric customer managed KMS key, it is used instead of the Amazon Web
        Services managed KMS key. Amazon EBS does not support asymmetric KMS keys. If you delete or disable the customer
        managed KMS key that you specified for use with encryption by default, your instances will fail to launch. For
        more information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyEbsDefaultKmsKeyId"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyEbsDefaultKmsKeyIdRequest | ActionModifyEbsDefaultKmsKeyIdRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def reset_ebs_default_kms_key_id(
        self,
        body: ActionResetEbsDefaultKmsKeyIdRequest | ActionResetEbsDefaultKmsKeyIdRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Resets the default KMS key for EBS encryption for your account in this Region to the Amazon Web Services
        managed KMS key for EBS. After resetting the default KMS key to the Amazon Web Services managed KMS key, you can
        continue to encrypt by a customer managed KMS key by specifying it when you create the volume. For more
        information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetEbsDefaultKmsKeyId"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetEbsDefaultKmsKeyIdRequest | ActionResetEbsDefaultKmsKeyIdRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
