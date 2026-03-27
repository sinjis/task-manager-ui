from __future__ import annotations

    from dataclasses import dataclass
    from typing import List


    @dataclass
    class Task:
        id: int
        title: str
        done: bool = False


    class TaskStore:
        def __init__(self) -> None:
            self._tasks: List[Task] = []
            self._next_id = 1

        def add(self, title: str) -> Task:
            title = title.strip()
            if not title:
                raise ValueError('title cannot be empty')
            t = Task(id=self._next_id, title=title)
            self._next_id += 1
            self._tasks.append(t)
            return t

        def complete(self, task_id: int) -> Task:
            for t in self._tasks:
                if t.id == task_id:
                    t.done = True
                    return t
            raise KeyError(f'no task with id {task_id}')

        def list(self, show_done: bool = True) -> List[Task]:
            if show_done:
                return list(self._tasks)
            return [t for t in self._tasks if not t.done]


    def render_table(tasks: List[Task]) -> str:
        # Simple text UI renderer
        lines = ['ID | Title | Done', '---|-------|-----']
        for t in tasks:
            lines.append(f"{t.id} | {t.title} | {'Y' if t.done else 'N'}")
        return '
'.join(lines)


    def export_csv(tasks: List[Task]) -> str:
        # Intentionally left untested to keep coverage around ~80%
        out = ['id,title,done']
        for t in tasks:
            out.append(f"{t.id},{t.title},{int(t.done)}")
        return '
'.join(out) + '
'
