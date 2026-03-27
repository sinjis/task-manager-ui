from __future__ import annotations

from .core import TaskStore, render_table


def demo_output() -> str:
    store = TaskStore()
    store.add('Buy milk')
    store.add('Write report')
    store.complete(1)
    return render_table(store.list())


if __name__ == '__main__':
    print(demo_output())
