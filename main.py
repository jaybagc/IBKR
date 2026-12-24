import asyncio
import os
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from urllib.parse import parse_qs, urlsplit

import httpx2
from mcp import ClientSession
from mcp.client.auth import OAuthClientProvider
from mcp.client.auth.exceptions import OAuthRegistrationError
from mcp.client.streamable_http import streamable_http_client
from mcp.shared.auth import AuthorizationCodeResult, OAuthClientInformationFull, OAuthClientMetadata, OAuthToken
from pydantic import AnyUrl


IBKR_MCP_URL = "https://api.ibkr.com/v1/api/mcp-public"


class MemoryTokenStorage:
    def __init__(self, client_info: OAuthClientInformationFull | None = None) -> None:
        self.tokens: OAuthToken | None = None
        self.client_info = client_info

    async def get_tokens(self) -> OAuthToken | None:
        return self.tokens

    async def set_tokens(self, tokens: OAuthToken) -> None:
        self.tokens = tokens

    async def get_client_info(self) -> OAuthClientInformationFull | None:
        return self.client_info

    async def set_client_info(self, client_info: OAuthClientInformationFull) -> None:
        self.client_info = client_info


async def main() -> None:
    loop = asyncio.get_running_loop()
    callback: asyncio.Future[dict[str, list[str]]] = loop.create_future()

    def receive_callback(params: dict[str, list[str]]) -> None:
        if not callback.done():
            callback.set_result(params)

    class CallbackHandler(BaseHTTPRequestHandler):
        def do_GET(self) -> None:
            target = urlsplit(self.path)
            params = parse_qs(target.query)
            if target.path != "/callback" or not ({"code", "error"} & params.keys()):
                self.send_error(404)
                return

            loop.call_soon_threadsafe(receive_callback, params)
            self.send_response(200)
            self.send_header("Content-Type", "text/plain; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(b"IBKR authorization response received. Return to the terminal.")

        def log_message(self, format: str, *args: object) -> None:
            # The callback URL contains a short-lived authorization code.
            pass

    async def open_browser(url: str) -> None:
        print("Complete IBKR sign-in and authorization in your browser.")
        if not await asyncio.to_thread(webbrowser.open, url):
            print(f"Open this authorization URL in your browser:\n{url}")

    async def wait_for_callback() -> AuthorizationCodeResult:
        try:
            params = await asyncio.wait_for(callback, timeout=300)
        except TimeoutError as exc:
            raise RuntimeError("Timed out waiting for IBKR authorization.") from exc
        if "error" in params:
            raise RuntimeError("IBKR did not grant authorization.")
        return AuthorizationCodeResult(
            code=params["code"][0],
            state=params.get("state", [""])[0] or None,
            iss=params.get("iss", [""])[0] or None,
        )

    client_id = os.getenv("IBKR_MCP_CLIENT_ID")
    callback_port = int(os.getenv("IBKR_MCP_CALLBACK_PORT", "3030")) if client_id else 0
    with ThreadingHTTPServer(("127.0.0.1", callback_port), CallbackHandler) as server:
        redirect_uri = AnyUrl(f"http://127.0.0.1:{server.server_port}/callback")
        auth = OAuthClientProvider(
            server_url=IBKR_MCP_URL,
            client_metadata=OAuthClientMetadata(
                client_name="IBKR MCP Python Client",
                redirect_uris=[redirect_uri],
                token_endpoint_auth_method="none",
                grant_types=["authorization_code", "refresh_token"],
                response_types=["code"],
                scope="mcp.read",
            ),
            storage=MemoryTokenStorage(
                OAuthClientInformationFull(
                    client_id=client_id,
                    redirect_uris=[redirect_uri],
                    token_endpoint_auth_method="none",
                )
                if client_id
                else None
            ),
            redirect_handler=open_browser,
            callback_handler=wait_for_callback,
        )
        thread = Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            async with httpx2.AsyncClient(auth=auth, timeout=httpx2.Timeout(30, read=300)) as http:
                async with streamable_http_client(IBKR_MCP_URL, http_client=http) as (read, write):
                    async with ClientSession(read, write) as session:
                        await session.initialize()
                        tools = await session.list_tools()
                        print("Connected to IBKR MCP. Available tools:")
                        for tool in tools.tools:
                            print(f"- {tool.name}")
        finally:
            await asyncio.to_thread(server.shutdown)
            thread.join()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except* OAuthRegistrationError as errors:
        raise SystemExit(
            f"IBKR OAuth client registration failed. {errors.exceptions[0]}\n"
            "If you have an IBKR-approved public OAuth client, set IBKR_MCP_CLIENT_ID "
            "and register http://127.0.0.1:3030/callback as its redirect URI. "
            "Set IBKR_MCP_CALLBACK_PORT if your registered URI uses a different port."
        ) from None
