import subprocess
import tempfile
import unittest
from pathlib import Path, PurePosixPath

from leetcode_index import discover, grouped, render, tracked, topic_map, write_generated


class IndexTests(unittest.TestCase):
    def test_topic_map(self):
        topics = topic_map('# Notes\n## Array\n[123-test](123-test)\n# LeetCode Topics\n## Array\n[0001-two-sum](https://github.com/test/repo/tree/main/0001-two-sum)\n## Hash Table\n[0001-two-sum](0001-two-sum)\n')
        self.assertEqual(topics['two-sum'], {'array', 'hash table'})
        self.assertNotIn('test', topics)

    def test_index_includes_manual_and_synced_without_copying(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            subprocess.run(['git', 'init', '-q', temp], check=True)
            subprocess.run(['git', '-C', temp, 'config', 'user.name', 'Test'], check=True)
            subprocess.run(['git', '-C', temp, 'config', 'user.email', 'test@example.com'], check=True)
            for name, content in {
                'Arrays/Existing Solution.py': 'print(1)\n',
                '0001-two-sum/README.md': '<h2><a href="https://leetcode.com/problems/two-sum/">1. Two Sum</a></h2><h3>Easy</h3>\nTopics: Array, Hash Table\n',
                '0001-two-sum/two-sum.py': 'print(2)\n',
                '0001-two-sum/two-sum.java': 'class Solution {}\n',
                'LeetCode/python/0002-add-two-numbers/README.md': '[Add Two Numbers](https://leetcode.com/problems/add-two-numbers/)\n',
                'LeetCode/python/0002-add-two-numbers/solution.py': 'print(3)\n',
            }.items():
                path = root / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content)
            subprocess.run(['git', '-C', temp, 'add', '.'], check=True)
            subprocess.run(['git', '-C', temp, 'commit', '-qm', 'Fixture'], check=True)
            groups = grouped(discover(root, tracked(root), {}, True))
            self.assertEqual(len(groups), 3)
            two = next(g for g in groups if g['key'] == 'sync:two-sum')
            self.assertEqual(two['folders'], {'Arrays', 'hash_maps'})
            self.assertEqual(len(two['paths']), 2)
            unknown = next(g for g in groups if g['key'] == 'sync:add-two-numbers')
            self.assertFalse(unknown['folders'])
            page = render('Array', [two], PurePosixPath('Arrays'))
            self.assertIn('../0001-two-sum/two-sum.py', page)
            self.assertIn('https://leetcode.com/problems/two-sum/', page)
            write_generated(root / 'Arrays' / 'LEETCODE_INDEX.md', page)
            write_generated(root / 'Arrays' / 'LEETCODE_INDEX.md', page)
            self.assertEqual((root / 'Arrays/Existing Solution.py').read_text(), 'print(1)\n')
            with self.assertRaises(RuntimeError):
                write_generated(root / 'Arrays/Existing Solution.py', page)


if __name__ == '__main__':
    unittest.main()
