from __future__ import annotations

import os
from collections.abc import Awaitable, Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.amazon_gamelift import AsyncAmazonGamelift
from .apis.applications import AsyncApplications
from .apis.container_fleet_api import AsyncContainerFleetApi
from .apis.container_group_definition_api import AsyncContainerGroupDefinitionApi
from .apis.operations import AsyncOperations
from .apis.streamgroups import AsyncStreamgroups
from .apis.streamsessions import AsyncStreamsessions
from .apis.streamurls import AsyncStreamurls
from .auth import AsyncAuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonGameliftClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    AsyncApiKeyHeaderScheme,
    AsyncHttpClient,
    AsyncHttpx2Client,
    AsyncRawClient,
    AsyncSdkHook,
    AsyncSdkHooksDict,
    LoggingOptionsOrDict,
    RetryOptionsOrDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AsyncAmazonGameliftClient(BaseAmazonGameliftClient[AsyncRawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[AsyncSdkHook] | AsyncSdkHooksDict | None = None,
        custom_async_http_client: AsyncHttpClient | None = None,
        sigv4: str | Callable[[], Awaitable[str]] | None = None,
        sigv4_gameliftstreams: str | Callable[[], Awaitable[str]] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = AsyncRawClient(
            http_client=(
                custom_async_http_client if custom_async_http_client is not None else AsyncHttpx2Client(timeout=timeout)
            ),
            retry_options=self._retry_options,
            logging_options=self._logging_options,
            hooks=hooks if hooks is not None else [],
            global_headers=[
                param[str]("User-Agent", "AmazonGameliftClient/0.1.0 Python"),
                param[str]("X-APIMatic-Lang", "Python"),
                param[str]("X-APIMatic-Package-Version", "0.1.0"),
                param[str]("X-APIMatic-Gen-Version", "4.0.0"),
                param[str]("X-APIMatic-OS", OPERATING_SYSTEM),
                param[str]("X-APIMatic-Runtime", PYTHON_RUNTIME),
            ],
        )
        if sigv4 is None:
            sigv4 = os.environ.get("AMAZON_GAMELIFT_SIGV4", "").strip() or None
        if sigv4_gameliftstreams is None:
            sigv4_gameliftstreams = os.environ.get("AMAZON_GAMELIFT_SIGV4_GAMELIFTSTREAMS", "").strip() or None
        self._auth = AsyncAuthSchemes(
            sigv4=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4)
                if sigv4 is not None
                else UnconfiguredAuthScheme("sigv4")
            ),
            sigv4_gameliftstreams=(
                AsyncApiKeyHeaderScheme("Authorization", sigv4_gameliftstreams)
                if sigv4_gameliftstreams is not None
                else UnconfiguredAuthScheme("sigv4_gameliftstreams")
            ),
        )

    @cached_property
    def amazon_gamelift(self) -> AsyncAmazonGamelift:
        return AsyncAmazonGamelift(self._raw_client, self._server, self._auth)

    @cached_property
    def applications(self) -> AsyncApplications:
        return AsyncApplications(self._raw_client, self._server, self._auth)

    @cached_property
    def container_fleet_api(self) -> AsyncContainerFleetApi:
        return AsyncContainerFleetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def container_group_definition_api(self) -> AsyncContainerGroupDefinitionApi:
        return AsyncContainerGroupDefinitionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> AsyncOperations:
        return AsyncOperations(self._raw_client, self._server, self._auth)

    @cached_property
    def streamgroups(self) -> AsyncStreamgroups:
        return AsyncStreamgroups(self._raw_client, self._server, self._auth)

    @cached_property
    def streamsessions(self) -> AsyncStreamsessions:
        return AsyncStreamsessions(self._raw_client, self._server, self._auth)

    @cached_property
    def streamurls(self) -> AsyncStreamurls:
        return AsyncStreamurls(self._raw_client, self._server, self._auth)

    async def aclose(self) -> None:
        await self._raw_client.http_client.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        await self.aclose()


AsyncClient = AsyncAmazonGameliftClient
