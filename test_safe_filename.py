import unittest
from safe_filename import safe_filename
class T(unittest.TestCase):
    def test_basic(self): self.assertEqual(safe_filename("My Video: Final!!.MP4"),"my-video-final.mp4")
    def test_accents(self): self.assertEqual(safe_filename("Café déjà vu.txt"),"cafe-deja-vu.txt")
if __name__=="__main__": unittest.main()
