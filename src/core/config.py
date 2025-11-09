import os

from dynaconf import Dynaconf

from core.logging import logger

settings = Dynaconf(
    environments=True,
    envvar_prefix="FASTAPI",
    settings_files=["config/settings.toml", "config/.secrets.toml"],
    load_dotenv=True,
)

# Detect environment
current_env = os.getenv("FASTAPI_ENV", settings.get("CURRENT_ENV", "default"))
settings.set("CURRENT_ENV", current_env)

# Dynamically build PostgreSQL URL
db_user = os.getenv("DBUSER", settings.DBUSER)
db_pass = os.getenv("DBPASSWORD", settings.DBPASSWORD)
db_server = os.getenv("DBSERVER", settings.DBSERVER)
db_port = os.getenv("DBPORT", settings.DBPORT)
db_name = os.getenv("DBNAME", settings.DBNAME)

database_url = (
    f"postgresql+asyncpg://{db_user}:{db_pass}@{db_server}:{db_port}/{db_name}"
)
settings.set("DATABASE_URL", database_url)

logger.info(f"[Config] Environment loaded: {settings.CURRENT_ENV.upper()}")
logger.debug(f"[Config] Database URL: {settings.DATABASE_URL}")
