from wsgiref.simple_server import make_server


def application(environ, start_response):
    """Minimal WSGI app that returns a friendly hello world page."""
    status = "200 OK"
    body = b"Hola mundo desde DevOps CI/CD con GitHub Actions"
    headers = [
        ("Content-Type", "text/plain; charset=utf-8"),
        ("Content-Length", str(len(body))),
    ]
    start_response(status, headers)
    return [body]


if __name__ == "__main__":
    host = "0.0.0.0"
    port = 8000
    with make_server(host, port, application) as server:
        print(f"Servidor iniciado en http://{host}:{port}")
        server.serve_forever()
