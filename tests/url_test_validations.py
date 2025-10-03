import unittest
from urllib.parse import ParseResult
from components import validate_Url

EMPTY_STRING_LITERAL = b''

class TestValidateUrl(unittest.TestCase):
    """Test cases for validate_Url function"""
    
    def test_valid_http_url(self):
        """Test valid HTTP URL"""
        result = validate_Url("http://example.com")
        print(f"what is my result {result }")
        #just acess the tuple 
        self.assertEqual(result[0], True)

    def test_invalid_type_url(self):
        result = validate_Url(123)
         #just acess the tuple 
        self.assertEqual(result[0], False)
        self.assertEqual(result[2], "URL must be a string")

    def test_empty_string_url(self):
        result = validate_Url('')
        self.assertEqual(result[0], False)
        self.assertEqual(result[2], "URL cannot be empty")

    def test_space_in_url(self):
        result = validate_Url("http://example.com/ /Hello")
        self.assertEqual(result[0], False)
        self.assertEqual(result[2], "URL cannot contain spaces")

    def test_invalid_scheme_in_url(self):
        result = validate_Url("usa://example.com")
        self.assertEqual(result[0], False)
        self.assertEqual("Invalid scheme" in result[2], True)

    def test_invalid_domain_format_url(self):
        result = validate_Url("https://example_com")
        self.assertEqual(result[0], False)
        self.assertEqual("Invalid domain format:" in result[2], True)

    def test_invalid_netloc__url(self):
        result = validate_Url("http://")
        self.assertEqual(result[0], False)
        self.assertEqual(result[2], "URL must have a domain")


    

    

if __name__ == "__main__":
    unittest.main()