from pydantic import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://user:pass@localhost:5432/reelsdb"
    REDIS_URL: str = "redis://localhost:6379/0"
    S3_BUCKET: str = ""
    AWS_ACCESS_KEY_ID: str = ""
    AWS_SECRET_ACCESS_KEY: str = ""
    AWS_REGION: str = "us-east-1"

    META_APP_ID: str = ""
    META_APP_SECRET: str = ""
    META_PAGE_ID: str = ""
    IG_USER_ID: str = ""
    META_ACCESS_TOKEN: str = ""

    class Config:
        env_file = ".env"

settings = Settings()
