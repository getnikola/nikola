"""Tests for the auto command's rebuild queue."""

import asyncio
from types import SimpleNamespace

import pytest

from nikola.log import get_logger
from nikola.plugins.command import auto

watchdog_events = pytest.importorskip('watchdog.events')


@pytest.mark.parametrize('name, should_rebuild', [('post.md', True), ('.post.md', False)])
def test_windows_rebuild_after_file_deletion(tmp_path, monkeypatch, name, should_rebuild):
    """A deleted file has no Windows attributes, but normal path filters still apply."""
    monkeypatch.setattr(auto, 'sys', SimpleNamespace(platform='win32'))
    monkeypatch.chdir(tmp_path)
    path = tmp_path / name
    path.write_text('post', encoding='utf-8')
    path.unlink()
    command = auto.CommandAuto()
    command.logger = get_logger(command.name)

    async def dispatch():
        command.rebuild_queue = asyncio.Queue()
        await command.queue_rebuild(watchdog_events.FileDeletedEvent(name))
        if should_rebuild:
            _, queued_path = command.rebuild_queue.get_nowait()
            assert queued_path == name
        assert command.rebuild_queue.empty()

    asyncio.run(dispatch())
