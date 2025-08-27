from .server import app  # <-- no dot import if server.py is in the same folder


def main():
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)


if __name__ == "__main__":
    main()
