from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from langgraph.checkpoint.sqlite import SqliteSaver
from langgraph.types import Command

from review import build


class ReviewTest(unittest.TestCase):
    def test_resume_after_reopening_database(self):
        with TemporaryDirectory() as directory:
            database = str(Path(directory) / "review.sqlite")
            decisions = {"edit": "verified summary", "reject": None}
            with SqliteSaver.from_conn_string(database) as saver:
                graph = build(saver)
                for thread in decisions:
                    config = {"configurable": {"thread_id": thread}}
                    draft = f"draft for {thread}"
                    result = graph.invoke({"draft": draft}, config)
                    self.assertEqual(result["__interrupt__"][0].value, {"draft": draft})
                    self.assertNotIn("reviewed", result)

            with SqliteSaver.from_conn_string(database) as saver:
                graph = build(saver)
                for thread, decision in decisions.items():
                    with self.subTest(thread=thread):
                        config = {"configurable": {"thread_id": thread}}
                        self.assertEqual(graph.get_state(config).values["draft"], f"draft for {thread}")
                        result = graph.invoke(Command(resume={"text": decision}), config)
                        self.assertEqual(result["reviewed"], decision)
                        self.assertFalse(graph.get_state(config).next)


if __name__ == "__main__":
    unittest.main()

