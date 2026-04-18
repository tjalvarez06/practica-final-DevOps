import unittest

from app import application


class HelloWorldAppTest(unittest.TestCase):
    def test_home_returns_hello_world_message(self):
        captured = {}

        def start_response(status, headers):
            captured["status"] = status
            captured["headers"] = dict(headers)

        response = b"".join(
            application(
                {
                    "REQUEST_METHOD": "GET",
                    "PATH_INFO": "/",
                    "SERVER_NAME": "localhost",
                    "SERVER_PORT": "8000",
                    "wsgi.url_scheme": "http",
                },
                start_response,
            )
        )

        self.assertEqual(captured["status"], "200 OK")
        self.assertIn("text/plain", captured["headers"]["Content-Type"])
        self.assertEqual(
            response.decode("utf-8"),
            "Hola mundo desde DevOps CI/CD con GitHub Actions",
        )


if __name__ == "__main__":
    unittest.main()
