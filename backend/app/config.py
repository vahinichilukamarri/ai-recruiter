from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    DB_CON_STR: str
    PROJECT_NAME: str = "Recruiter-AI Backend"
    VERSION: str = "1.0.0"
    ENV: str = "production"
    PORT: int = 5000

    @property
    def sqlalchemy_database_url(self) -> str:
        """
        Convert libpq connection string to SQLAlchemy URL.
        Input:  dbname=defaultdb user=avnadmin password=... host=... port=18636 sslmode=require
        Output: postgresql+psycopg://avnadmin:...@host:18636/defaultdb?sslmode=require
        """
        parts: dict[str, str] = {}
        for token in self.DB_CON_STR.split():
            if "=" in token:
                k, v = token.split("=", 1)
                parts[k.strip()] = v.strip()

        user = parts.get("user", "")
        password = parts.get("password", "")
        host = parts.get("host", "")
        port = parts.get("port", "5432")
        dbname = parts.get("dbname", "")
        sslmode = parts.get("sslmode", "require")

        return (
            f"postgresql+psycopg://{user}:{password}@{host}:{port}/{dbname}"
            f"?sslmode={sslmode}"
        )


settings = Settings()