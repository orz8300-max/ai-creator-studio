import unittest

from prompt_builder import build_prompt


class PromptBuilderTests(unittest.TestCase):
    def test_includes_core_inputs(self):
        prompt = build_prompt(
            theme="夜班交接",
            scene="检修车间",
            genre="都市职场",
            duration="2 分钟",
            formats=["竖屏 9:16"],
            style="写实电影质感",
            dialogue="普通话",
            extra="主角保持同一套工装",
        )
        self.assertIn("夜班交接", prompt)
        self.assertIn("检修车间", prompt)
        self.assertIn("竖屏 9:16", prompt)
        self.assertIn("主角保持同一套工装", prompt)

    def test_empty_format_has_fallback(self):
        prompt = build_prompt(
            theme="主题",
            scene="场景",
            genre="其他",
            duration="1 分钟",
            formats=[],
            style="",
            dialogue="",
            extra="",
        )
        self.assertIn("请给出建议", prompt)
        self.assertIn("写实电影质感", prompt)
        self.assertIn("普通话中文对白", prompt)
        self.assertIn("需由专业人员审核", prompt)


if __name__ == "__main__":
    unittest.main()
