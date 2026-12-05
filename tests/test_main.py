import runpy
from pathlib import Path

import pytest
from pytest_mock import MockerFixture

MAIN_PATH = Path(__file__).parent.parent / "src" / "main.py"


@pytest.mark.parametrize(
    ("env_name", "expected"),
    [
        pytest.param(None, "Hello, world!", id="default-name"),
        pytest.param("Ada", "Hello, Ada!", id="name-from-env"),
    ],
)
def test_main_logs_greeting(
    mocker: MockerFixture, env_name: str | None, expected: str
) -> None:
    env = {} if env_name is None else {"NAME": env_name}
    mocker.patch.dict("os.environ", env, clear=True)
    info = mocker.patch("loguru.logger.info")

    runpy.run_path(str(MAIN_PATH), run_name="__main__")

    info.assert_called_once_with(expected)


def test_importing_main_does_not_log(mocker: MockerFixture) -> None:
    info = mocker.patch("loguru.logger.info")

    runpy.run_path(str(MAIN_PATH), run_name="main")

    info.assert_not_called()
