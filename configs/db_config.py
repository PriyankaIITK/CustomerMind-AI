from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import make_url


class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int

    @property
    def database_url(self):
        return make_url(self.DATABASE_URL).set(
            drivername="postgresql+psycopg"
        ).render_as_string(hide_password=False)

    @property
    def postgres_conn_string(self):
        return make_url(self.DATABASE_URL).set(
            drivername="postgresql"
        ).render_as_string(hide_password=False)

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()