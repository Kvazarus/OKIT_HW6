import os
import shutil
import socket
import time
from pathlib import Path
from subprocess import PIPE, STDOUT, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_server_ready(process: Popen, port: int, log_path: Path) -> None:
    # The server prints this only after registering every HTTP route.
    ready_message = f"Server is running on http://localhost:{port}"
    deadline = time.monotonic() + 30
    while time.monotonic() < deadline and process.poll() is None:
        if ready_message in log_path.read_text(encoding="utf-8", errors="replace"):
            return
        time.sleep(0.1)
    output = log_path.read_text(encoding="utf-8", errors="replace")
    raise RuntimeError(f"Java server failed to start on port {port}\n{output}")


def _stop_server(process: Popen) -> None:
    try:
        process.communicate("stop\n", timeout=5)
    except TimeoutExpired:
        process.terminate()
        try:
            process.communicate(timeout=3)
        except TimeoutExpired:
            process.kill()
            process.communicate()


@pytest.fixture(scope="module")
def server_url(tmp_path_factory):
    server_url = os.getenv("SERVER_URL")
    if server_url:
        yield server_url
        return

    project_root = Path(__file__).resolve().parents[4]
    server_dir = tmp_path_factory.mktemp("server")
    for jar_path in (project_root / "server").glob("*.jar"):
        shutil.copy2(jar_path, server_dir)

    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        port = sock.getsockname()[1]

    log_path = server_dir / "server.log"
    with log_path.open("wb") as log:
        process = Popen(
            ["java", "-jar", "HomeTask04Java.jar", str(port)],
            cwd=server_dir,
            stdin=PIPE,
            stdout=log,
            stderr=STDOUT,
            text=True,
        )
        try:
            _wait_server_ready(process, port, log_path)
            yield f"http://127.0.0.1:{port}"
        finally:
            _stop_server(process)


class TestServerClientSystem:
    def test_client_register_success(self, server_url):
        client = Client(server_url, None)
        login = f"register_{uuid4().hex}"

        account = client.register(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)

    def test_client_login_success(self, server_url):
        client = Client(server_url, None)
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        assert client.logout(account)

        account = client.login(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)

    def test_client_updates_balance(self, server_url):
        client = Client(server_url, None)
        account = client.register(f"balance_{uuid4().hex}", "somePassword")
        assert account is not None
        try:
            assert client.get_balance(account) == pytest.approx(0.0)
            assert client.deposit(account, 20.0) == pytest.approx(20.0)
            assert client.withdraw(account, 7.5) == pytest.approx(12.5)
            assert client.get_balance(account) == pytest.approx(12.5)
        finally:
            client.logout(account)
