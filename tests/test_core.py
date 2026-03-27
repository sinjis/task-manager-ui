import pytest

from task_manager_ui.core import TaskStore, render_table


def test_add_and_list():
    s = TaskStore()
    s.add('A')
    s.add('B')
    tasks = s.list()
    assert [t.title for t in tasks] == ['A', 'B']
    assert [t.done for t in tasks] == [False, False]


def test_add_rejects_empty():
    s = TaskStore()
    with pytest.raises(ValueError):
        s.add('   ')


def test_complete_marks_done():
    s = TaskStore()
    t = s.add('A')
    s.complete(t.id)
    assert s.list()[0].done is True


def test_complete_unknown_raises():
    s = TaskStore()
    s.add('A')
    with pytest.raises(KeyError):
        s.complete(999)


def test_render_table_contains_headers_and_rows():
    s = TaskStore()
    s.add('A')
    out = render_table(s.list())
    assert 'ID | Title | Done' in out
    assert '1 | A | N' in out
