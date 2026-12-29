import uvicorn

from app import config, db

if __name__ == "__main__":
    db.init_db()
    uvicorn.run("app.api:app", host=config.LISTEN_HOST, port=config.LISTEN_PORT, log_level="info")
