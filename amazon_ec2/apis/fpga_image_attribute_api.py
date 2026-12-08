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
from ..models.action_describe_fpga_image_attribute_request import (
    ActionDescribeFpgaImageAttributeRequest,
    ActionDescribeFpgaImageAttributeRequestDict,
)
from ..models.action_modify_fpga_image_attribute_request import (
    ActionModifyFpgaImageAttributeRequest,
    ActionModifyFpgaImageAttributeRequestDict,
)
from ..models.action_reset_fpga_image_attribute_request import (
    ActionResetFpgaImageAttributeRequest,
    ActionResetFpgaImageAttributeRequestDict,
)
from ..server.server import Server


class FpgaImageAttributeApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FpgaImageAttributeApiWithRawResponse(client, server, auth)

    def describe_fpga_image_attribute(
        self,
        body: ActionDescribeFpgaImageAttributeRequest | ActionDescribeFpgaImageAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified attribute of the specified Amazon FPGA Image (AFI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_fpga_image_attribute(body, request_options=request_options))

    def modify_fpga_image_attribute(
        self,
        body: ActionModifyFpgaImageAttributeRequest | ActionModifyFpgaImageAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified attribute of the specified Amazon FPGA Image (AFI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.modify_fpga_image_attribute(body, request_options=request_options))

    def reset_fpga_image_attribute(
        self,
        body: ActionResetFpgaImageAttributeRequest | ActionResetFpgaImageAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Resets the specified attribute of the specified Amazon FPGA Image (AFI) to its default value. You can only
        reset the load permission attribute.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.reset_fpga_image_attribute(body, request_options=request_options))

    @property
    def with_raw_response(self) -> FpgaImageAttributeApiWithRawResponse:
        return self._with_raw_response


class AsyncFpgaImageAttributeApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFpgaImageAttributeApiWithRawResponse(client, server, auth)

    async def describe_fpga_image_attribute(
        self,
        body: ActionDescribeFpgaImageAttributeRequest | ActionDescribeFpgaImageAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the specified attribute of the specified Amazon FPGA Image (AFI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(
            await self._with_raw_response.describe_fpga_image_attribute(body, request_options=request_options)
        )

    async def modify_fpga_image_attribute(
        self,
        body: ActionModifyFpgaImageAttributeRequest | ActionModifyFpgaImageAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Modifies the specified attribute of the specified Amazon FPGA Image (AFI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.modify_fpga_image_attribute(body, request_options=request_options))

    async def reset_fpga_image_attribute(
        self,
        body: ActionResetFpgaImageAttributeRequest | ActionResetFpgaImageAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Resets the specified attribute of the specified Amazon FPGA Image (AFI) to its default value. You can only
        reset the load permission attribute.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.reset_fpga_image_attribute(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFpgaImageAttributeApiWithRawResponse:
        return self._with_raw_response


class FpgaImageAttributeApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def describe_fpga_image_attribute(
        self,
        body: ActionDescribeFpgaImageAttributeRequest | ActionDescribeFpgaImageAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified attribute of the specified Amazon FPGA Image (AFI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeFpgaImageAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeFpgaImageAttributeRequest | ActionDescribeFpgaImageAttributeRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def modify_fpga_image_attribute(
        self,
        body: ActionModifyFpgaImageAttributeRequest | ActionModifyFpgaImageAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified attribute of the specified Amazon FPGA Image (AFI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyFpgaImageAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyFpgaImageAttributeRequest | ActionModifyFpgaImageAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def reset_fpga_image_attribute(
        self,
        body: ActionResetFpgaImageAttributeRequest | ActionResetFpgaImageAttributeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Resets the specified attribute of the specified Amazon FPGA Image (AFI) to its default value. You can only
        reset the load permission attribute.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetFpgaImageAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetFpgaImageAttributeRequest | ActionResetFpgaImageAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncFpgaImageAttributeApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def describe_fpga_image_attribute(
        self,
        body: ActionDescribeFpgaImageAttributeRequest | ActionDescribeFpgaImageAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the specified attribute of the specified Amazon FPGA Image (AFI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeFpgaImageAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionDescribeFpgaImageAttributeRequest | ActionDescribeFpgaImageAttributeRequestDict](
                    "body", body
                ),
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def modify_fpga_image_attribute(
        self,
        body: ActionModifyFpgaImageAttributeRequest | ActionModifyFpgaImageAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Modifies the specified attribute of the specified Amazon FPGA Image (AFI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ModifyFpgaImageAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionModifyFpgaImageAttributeRequest | ActionModifyFpgaImageAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def reset_fpga_image_attribute(
        self,
        body: ActionResetFpgaImageAttributeRequest | ActionResetFpgaImageAttributeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Resets the specified attribute of the specified Amazon FPGA Image (AFI) to its default value. You can only
        reset the load permission attribute.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=ResetFpgaImageAttribute"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(
                param[ActionResetFpgaImageAttributeRequest | ActionResetFpgaImageAttributeRequestDict]("body", body)
            ),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
