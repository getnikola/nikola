"""Tests for the galleries task."""

import json

from nikola.plugins.task.galleries import json_for_html


def test_json_for_html_escapes_markup():
    data = [{'title': 'A </script><b>&amp; B', 'url': 'a.jpg'}]

    dumped = json_for_html(data)

    assert '<' not in dumped
    assert '>' not in dumped
    assert '&' not in dumped
    assert json.loads(dumped) == data


def test_json_for_html_plain_data_unchanged():
    data = [{'title': 'Tesla', 'size': {'w': 10, 'h': 20}}]

    assert json_for_html(data) == json.dumps(data, sort_keys=True)
