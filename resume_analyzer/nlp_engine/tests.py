import unittest

from .job_matching import similarity_scores
from .resume_analysis import analyze, split_sections
from .skill_extraction import extract_skills

SKILLS = [("Python", "language", []), ("Java", "language", []), ("C++", "language", []),
          ("Go", "language", ["golang"])]


class NlpTests(unittest.TestCase):
    def test_skills_respect_word_boundaries(self):
        found = extract_skills("I go to college. JavaScript, C++ and Python.", SKILLS)
        self.assertEqual(set(found), {"Python", "C++"})

    def test_sections(self):
        s = split_sections("Education:\nB.Tech\nExperience\nIntern")
        self.assertEqual(s, {"education": "B.Tech", "experience": "Intern"})

    def test_ranking(self):
        a, b = similarity_scores("Python Django SQL", ["Django SQL developer", "Sales manager"])
        self.assertGreater(a, b)

    def test_edge_cases(self):
        self.assertEqual(similarity_scores("", [""]), [0.0])
        self.assertEqual(similarity_scores("x", []), [])
        self.assertTrue(analyze("", {})["suggestions"])


if __name__ == "__main__":
    unittest.main()
