# # tests.py

# import unittest
from functions.get_files_info import get_files_info


# class TestGetFilesInfo(unittest.TestCase):
#     def setUp(self):
#         self.func = get_files_info

#     def test_1(self):
#         result = self.func("calculator", ".")
#         self.assertEqual(result, 8)

#     def test_2(self):
#         result = self.func("calculator", "pkg")
#         self.assertEqual(result, 6)

#     def test_3(self):
#         result = self.func("calculator", "/bin")
#         self.assertEqual(result, 12)

#     def test_4(self):
#         result = self.func("calculator", "../")
#         self.assertEqual(result, 5)

if __name__ == "__main__":
    # unittest.main()
    print("Result for current directory")
    print(get_files_info("calculator", "."))
    print("\n")

    print("Result for 'pkg' directory")
    print(get_files_info("calculator", "pkg"))
    print("\n")

    print("Result for '/bin' directory")
    print(get_files_info("calculator", "/bin"))
    print("\n")

    print("Result for '../' directory")
    print(get_files_info("calculator", "../"))
    print("\n")
