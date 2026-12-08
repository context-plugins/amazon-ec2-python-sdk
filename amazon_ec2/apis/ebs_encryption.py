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
from ..models.action_disable_ebs_encryption_by_default_request import (
    ActionDisableEbsEncryptionByDefaultRequest,
    ActionDisableEbsEncryptionByDefaultRequestDict,
)
from ..models.action_enable_ebs_encryption_by_default_request import (
    ActionEnableEbsEncryptionByDefaultRequest,
    ActionEnableEbsEncryptionByDefaultRequestDict,
)
from ..models.action_get_ebs_encryption_by_default_request import (
    ActionGetEbsEncryptionByDefaultRequest,
    ActionGetEbsEncryptionByDefaultRequestDict,
)
from ..server.server import Server


class EbsEncryption:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = EbsEncryptionWithRawResponse(client, server, auth)

    def disable_ebs_encryption_by_default(
        self,
        body: ActionDisableEbsEncryptionByDefaultRequest | ActionDisableEbsEncryptionByDefaultRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Disables EBS encryption by default for your account in the current Region. After you disable encryption by
        default, you can still create encrypted volumes by enabling encryption when you create each volume. Disabling
        encryption by default does not change the encryption status of your existing volumes. For more information, see
        Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.disable_ebs_encryption_by_default(body, request_options=request_options))

    def enable_ebs_encryption_by_default(
        self,
        body: ActionEnableEbsEncryptionByDefaultRequest | ActionEnableEbsEncryptionByDefaultRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Enables EBS encryption by default for your account in the current Region. After you enable encryption by
        default, the EBS volumes that you create are always encrypted, either using the default KMS key or the KMS key
        that you specified when you created each volume. For more information, see Amazon EBS encryption in the Amazon
        EBS User Guide. Enabling encryption by default has no effect on the encryption status of your existing volumes.
        After you enable encryption by default, you can no longer launch instances using instance types that do not
        support encryption. For more information, see Supported instance types.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.enable_ebs_encryption_by_default(body, request_options=request_options))

    def get_ebs_encryption_by_default(
        self,
        body: ActionGetEbsEncryptionByDefaultRequest | ActionGetEbsEncryptionByDefaultRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes whether EBS encryption by default is enabled for your account in the current Region. For more
        information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.get_ebs_encryption_by_default(body, request_options=request_options))

    @property
    def with_raw_response(self) -> EbsEncryptionWithRawResponse:
        return self._with_raw_response


class AsyncEbsEncryption:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncEbsEncryptionWithRawResponse(client, server, auth)

    async def disable_ebs_encryption_by_default(
        self,
        body: ActionDisableEbsEncryptionByDefaultRequest | ActionDisableEbsEncryptionByDefaultRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Disables EBS encryption by default for your account in the current Region. After you disable encryption by
        default, you can still create encrypted volumes by enabling encryption when you create each volume. Disabling
        encryption by default does not change the encryption status of your existing volumes. For more information, see
        Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.disable_ebs_encryption_by_default(body, request_options=request_options)
        )

    async def enable_ebs_encryption_by_default(
        self,
        body: ActionEnableEbsEncryptionByDefaultRequest | ActionEnableEbsEncryptionByDefaultRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Enables EBS encryption by default for your account in the current Region. After you enable encryption by
        default, the EBS volumes that you create are always encrypted, either using the default KMS key or the KMS key
        that you specified when you created each volume. For more information, see Amazon EBS encryption in the Amazon
        EBS User Guide. Enabling encryption by default has no effect on the encryption status of your existing volumes.
        After you enable encryption by default, you can no longer launch instances using instance types that do not
        support encryption. For more information, see Supported instance types.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.enable_ebs_encryption_by_default(body, request_options=request_options)
        )

    async def get_ebs_encryption_by_default(
        self,
        body: ActionGetEbsEncryptionByDefaultRequest | ActionGetEbsEncryptionByDefaultRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes whether EBS encryption by default is enabled for your account in the current Region. For more
        information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.get_ebs_encryption_by_default(body, request_options=request_options)
        )

    @property
    def with_raw_response(self) -> AsyncEbsEncryptionWithRawResponse:
        return self._with_raw_response


class EbsEncryptionWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def disable_ebs_encryption_by_default(
        self,
        body: ActionDisableEbsEncryptionByDefaultRequest | ActionDisableEbsEncryptionByDefaultRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables EBS encryption by default for your account in the current Region. After you disable encryption by
        default, you can still create encrypted volumes by enabling encryption when you create each volume. Disabling
        encryption by default does not change the encryption status of your existing volumes. For more information, see
        Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableEbsEncryptionByDefault"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableEbsEncryptionByDefaultRequest | ActionDisableEbsEncryptionByDefaultRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def enable_ebs_encryption_by_default(
        self,
        body: ActionEnableEbsEncryptionByDefaultRequest | ActionEnableEbsEncryptionByDefaultRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables EBS encryption by default for your account in the current Region. After you enable encryption by
        default, the EBS volumes that you create are always encrypted, either using the default KMS key or the KMS key
        that you specified when you created each volume. For more information, see Amazon EBS encryption in the Amazon
        EBS User Guide. Enabling encryption by default has no effect on the encryption status of your existing volumes.
        After you enable encryption by default, you can no longer launch instances using instance types that do not
        support encryption. For more information, see Supported instance types.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableEbsEncryptionByDefault"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableEbsEncryptionByDefaultRequest | ActionEnableEbsEncryptionByDefaultRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def get_ebs_encryption_by_default(
        self,
        body: ActionGetEbsEncryptionByDefaultRequest | ActionGetEbsEncryptionByDefaultRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes whether EBS encryption by default is enabled for your account in the current Region. For more
        information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetEbsEncryptionByDefault"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetEbsEncryptionByDefaultRequest | ActionGetEbsEncryptionByDefaultRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncEbsEncryptionWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def disable_ebs_encryption_by_default(
        self,
        body: ActionDisableEbsEncryptionByDefaultRequest | ActionDisableEbsEncryptionByDefaultRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Disables EBS encryption by default for your account in the current Region. After you disable encryption by
        default, you can still create encrypted volumes by enabling encryption when you create each volume. Disabling
        encryption by default does not change the encryption status of your existing volumes. For more information, see
        Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DisableEbsEncryptionByDefault"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDisableEbsEncryptionByDefaultRequest | ActionDisableEbsEncryptionByDefaultRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def enable_ebs_encryption_by_default(
        self,
        body: ActionEnableEbsEncryptionByDefaultRequest | ActionEnableEbsEncryptionByDefaultRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Enables EBS encryption by default for your account in the current Region. After you enable encryption by
        default, the EBS volumes that you create are always encrypted, either using the default KMS key or the KMS key
        that you specified when you created each volume. For more information, see Amazon EBS encryption in the Amazon
        EBS User Guide. Enabling encryption by default has no effect on the encryption status of your existing volumes.
        After you enable encryption by default, you can no longer launch instances using instance types that do not
        support encryption. For more information, see Supported instance types.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=EnableEbsEncryptionByDefault"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionEnableEbsEncryptionByDefaultRequest | ActionEnableEbsEncryptionByDefaultRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def get_ebs_encryption_by_default(
        self,
        body: ActionGetEbsEncryptionByDefaultRequest | ActionGetEbsEncryptionByDefaultRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes whether EBS encryption by default is enabled for your account in the current Region. For more
        information, see Amazon EBS encryption in the Amazon EBS User Guide.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=GetEbsEncryptionByDefault"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionGetEbsEncryptionByDefaultRequest | ActionGetEbsEncryptionByDefaultRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
