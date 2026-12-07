from __future__ import annotations

import os
from collections.abc import Callable, Sequence
from functools import cached_property
from types import TracebackType

from typing_extensions import Self

from .apis.amazon_gamelift import AmazonGamelift
from .apis.applications import Applications
from .apis.container_fleet_api import ContainerFleetApi
from .apis.container_group_definition_api import ContainerGroupDefinitionApi
from .apis.operations import Operations
from .apis.streamgroups import Streamgroups
from .apis.streamsessions import Streamsessions
from .apis.streamurls import Streamurls
from .auth import AuthSchemes
from .base_client import DEFAULT_TIMEOUT, BaseAmazonGameliftClient
from .core import (
    OPERATING_SYSTEM,
    PYTHON_RUNTIME,
    ApiKeyHeaderScheme,
    HttpClient,
    Httpx2Client,
    LoggingOptionsOrDict,
    RawClient,
    RetryOptionsOrDict,
    SdkHook,
    SdkHooksDict,
    UnconfiguredAuthScheme,
    param,
)
from .server.server_config import ServerConfigOrDict


class AmazonGameliftClient(BaseAmazonGameliftClient[RawClient]):
    def __init__(
        self,
        *,
        server_config: ServerConfigOrDict | None = None,
        timeout: float = DEFAULT_TIMEOUT,
        retry_options: int | RetryOptionsOrDict | None = None,
        logging_options: LoggingOptionsOrDict | None = None,
        hooks: Sequence[SdkHook] | SdkHooksDict | None = None,
        custom_http_client: HttpClient | None = None,
        sigv4: str | Callable[[], str] | None = None,
        sigv4_gameliftstreams: str | Callable[[], str] | None = None,
    ) -> None:
        super().__init__(
            server_config=server_config, timeout=timeout, retry_options=retry_options, logging_options=logging_options
        )
        self._raw_client = RawClient(
            http_client=custom_http_client if custom_http_client is not None else Httpx2Client(timeout=timeout),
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
        self._auth = AuthSchemes(
            sigv4=ApiKeyHeaderScheme("Authorization", sigv4) if sigv4 is not None else UnconfiguredAuthScheme("sigv4"),
            sigv4_gameliftstreams=(
                ApiKeyHeaderScheme("Authorization", sigv4_gameliftstreams)
                if sigv4_gameliftstreams is not None
                else UnconfiguredAuthScheme("sigv4_gameliftstreams")
            ),
        )

    @cached_property
    def amazon_gamelift(self) -> AmazonGamelift:
        return AmazonGamelift(self._raw_client, self._server, self._auth)

    @cached_property
    def applications(self) -> Applications:
        return Applications(self._raw_client, self._server, self._auth)

    @cached_property
    def container_fleet_api(self) -> ContainerFleetApi:
        return ContainerFleetApi(self._raw_client, self._server, self._auth)

    @cached_property
    def container_group_definition_api(self) -> ContainerGroupDefinitionApi:
        return ContainerGroupDefinitionApi(self._raw_client, self._server, self._auth)

    @cached_property
    def operations(self) -> Operations:
        return Operations(self._raw_client, self._server, self._auth)

    @cached_property
    def streamgroups(self) -> Streamgroups:
        return Streamgroups(self._raw_client, self._server, self._auth)

    @cached_property
    def streamsessions(self) -> Streamsessions:
        return Streamsessions(self._raw_client, self._server, self._auth)

    @cached_property
    def streamurls(self) -> Streamurls:
        return Streamurls(self._raw_client, self._server, self._auth)

    def close(self) -> None:
        self._raw_client.http_client.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(
        self, exc_type: type[BaseException] | None, exc: BaseException | None, exc_tb: TracebackType | None
    ) -> None:
        self.close()


Client = AmazonGameliftClient
