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
from ..models.action_create_fpga_image_request import ActionCreateFpgaImageRequest, ActionCreateFpgaImageRequestDict
from ..models.action_delete_fpga_image_request import ActionDeleteFpgaImageRequest, ActionDeleteFpgaImageRequestDict
from ..models.action_describe_fpga_images_request import (
    ActionDescribeFpgaImagesRequest,
    ActionDescribeFpgaImagesRequestDict,
)
from ..server.server import Server


class FpgaImageApi:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = FpgaImageApiWithRawResponse(client, server, auth)

    def create_fpga_image(
        self,
        body: ActionCreateFpgaImageRequest | ActionCreateFpgaImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon FPGA Image (AFI) from the specified design checkpoint (DCP). The create operation is
        asynchronous. To verify that the AFI was successfully created and is ready for use, check the output logs. An
        AFI contains the FPGA bitstream that is ready to download to an FPGA. You can securely deploy an AFI on multiple
        FPGA-accelerated instances. For more information, see the Amazon Web Services FPGA Hardware Development Kit.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.create_fpga_image(body, request_options=request_options))

    def delete_fpga_image(
        self,
        body: ActionDeleteFpgaImageRequest | ActionDeleteFpgaImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Amazon FPGA Image (AFI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.delete_fpga_image(body, request_options=request_options))

    def describe_fpga_images(
        self,
        body: ActionDescribeFpgaImagesRequest | ActionDescribeFpgaImagesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the Amazon FPGA Images (AFIs) available to you. These include public AFIs, private AFIs that you
        own, and AFIs owned by other Amazon Web Services accounts for which you have load permissions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(self._with_raw_response.describe_fpga_images(body, request_options=request_options))

    @property
    def with_raw_response(self) -> FpgaImageApiWithRawResponse:
        return self._with_raw_response


class AsyncFpgaImageApi:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncFpgaImageApiWithRawResponse(client, server, auth)

    async def create_fpga_image(
        self,
        body: ActionCreateFpgaImageRequest | ActionCreateFpgaImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Creates an Amazon FPGA Image (AFI) from the specified design checkpoint (DCP). The create operation is
        asynchronous. To verify that the AFI was successfully created and is ready for use, check the output logs. An
        AFI contains the FPGA bitstream that is ready to download to an FPGA. You can securely deploy an AFI on multiple
        FPGA-accelerated instances. For more information, see the Amazon Web Services FPGA Hardware Development Kit.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.create_fpga_image(body, request_options=request_options))

    async def delete_fpga_image(
        self,
        body: ActionDeleteFpgaImageRequest | ActionDeleteFpgaImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Deletes the specified Amazon FPGA Image (AFI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.delete_fpga_image(body, request_options=request_options))

    async def describe_fpga_images(
        self,
        body: ActionDescribeFpgaImagesRequest | ActionDescribeFpgaImagesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> None:
        """Describes the Amazon FPGA Images (AFIs) available to you. These include public AFIs, private AFIs that you
        own, and AFIs owned by other Amazon Web Services accounts for which you have load permissions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Success

        Raises:
            ApiError: If the API responds with an error status code. ``error`` is ``RawError``."""
        return unwrap(await self._with_raw_response.describe_fpga_images(body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncFpgaImageApiWithRawResponse:
        return self._with_raw_response


class FpgaImageApiWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def create_fpga_image(
        self,
        body: ActionCreateFpgaImageRequest | ActionCreateFpgaImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an Amazon FPGA Image (AFI) from the specified design checkpoint (DCP). The create operation is
        asynchronous. To verify that the AFI was successfully created and is ready for use, check the output logs. An
        AFI contains the FPGA bitstream that is ready to download to an FPGA. You can securely deploy an AFI on multiple
        FPGA-accelerated instances. For more information, see the Amazon Web Services FPGA Hardware Development Kit.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateFpgaImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateFpgaImageRequest | ActionCreateFpgaImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def delete_fpga_image(
        self,
        body: ActionDeleteFpgaImageRequest | ActionDeleteFpgaImageRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Amazon FPGA Image (AFI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteFpgaImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteFpgaImageRequest | ActionDeleteFpgaImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    def describe_fpga_images(
        self,
        body: ActionDescribeFpgaImagesRequest | ActionDescribeFpgaImagesRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the Amazon FPGA Images (AFIs) available to you. These include public AFIs, private AFIs that you
        own, and AFIs owned by other Amazon Web Services accounts for which you have load permissions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeFpgaImages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeFpgaImagesRequest | ActionDescribeFpgaImagesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )


class AsyncFpgaImageApiWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def create_fpga_image(
        self,
        body: ActionCreateFpgaImageRequest | ActionCreateFpgaImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Creates an Amazon FPGA Image (AFI) from the specified design checkpoint (DCP). The create operation is
        asynchronous. To verify that the AFI was successfully created and is ready for use, check the output logs. An
        AFI contains the FPGA bitstream that is ready to download to an FPGA. You can securely deploy an AFI on multiple
        FPGA-accelerated instances. For more information, see the Amazon Web Services FPGA Hardware Development Kit.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=CreateFpgaImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionCreateFpgaImageRequest | ActionCreateFpgaImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def delete_fpga_image(
        self,
        body: ActionDeleteFpgaImageRequest | ActionDeleteFpgaImageRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Deletes the specified Amazon FPGA Image (AFI).

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DeleteFpgaImage"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDeleteFpgaImageRequest | ActionDeleteFpgaImageRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )

    async def describe_fpga_images(
        self,
        body: ActionDescribeFpgaImagesRequest | ActionDescribeFpgaImagesRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[None, RawError]:
        """Describes the Amazon FPGA Images (AFIs) available to you. These include public AFIs, private AFIs that you
        own, and AFIs owned by other Amazon Web Services accounts for which you have load permissions.

        Args:
            body: Value sent with the request.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/?Action=DescribeFpgaImages"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=form_body(param[ActionDescribeFpgaImagesRequest | ActionDescribeFpgaImagesRequestDict]("body", body)),
            auth_scheme=self._auth.sigv4,
            decoder=async_empty_response,
            error_mapper=raw_error_response,
            request_options=request_options,
        )
