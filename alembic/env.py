from logging.config import fileConfig    # Konfiguriert das Python-Logging anhand der alembic.ini

from sqlalchemy import engine_from_config  # Erstellt eine SQLAlchemy-Engine aus der Alembic-Konfiguration
from sqlalchemy import pool                # Verbindungspool-Strategien für SQLAlchemy

from alembic import context  # Alembic-Kontext: steuert den Migrationsablauf

from app.core.config import settings  # App-Konfiguration mit der Datenbank-URL
from app.db.session import Base       # Metadaten aller ORM-Modelle (für autogenerate)
import app.models.chat_model  # noqa: F401  # Modell importieren, damit Alembic die Tabellen kennt

config = context.config  # Liest die Alembic-Konfiguration (alembic.ini)

config.set_main_option("sqlalchemy.url", settings.DATABASE_URL)  # Setzt die DB-URL dynamisch aus der App-Konfiguration

if config.config_file_name is not None:
    fileConfig(config.config_file_name)  # Aktiviert das Logging aus der alembic.ini, sofern eine Datei angegeben ist

target_metadata = Base.metadata  # Übergibt die Modell-Metadaten an Alembic (ermöglicht --autogenerate)


def run_migrations_offline() -> None:  # Offline-Modus: Migrationen als SQL-Skript ausgeben, ohne echte DB-Verbindung
    url = config.get_main_option("sqlalchemy.url")  # Liest die DB-URL aus der Konfiguration
    context.configure(
        url=url,                               # Verbindungs-URL für den Offline-Modus
        target_metadata=target_metadata,       # Modell-Metadaten für den Vergleich
        literal_binds=True,                    # Werte werden direkt in das SQL eingebettet (kein Binding)
        dialect_opts={"paramstyle": "named"},  # SQL-Dialekt-Option für benannte Parameter
    )

    with context.begin_transaction():  # Öffnet eine Transaktion
        context.run_migrations()       # Führt die ausstehenden Migrationen aus


def run_migrations_online() -> None:  # Online-Modus: Migrationen direkt gegen die echte Datenbank ausführen
    connectable = engine_from_config(
        config.get_section(config.config_ini_section, {}),  # Liest den [alembic]-Abschnitt aus der alembic.ini
        prefix="sqlalchemy.",    # Filtert nur SQLAlchemy-relevante Einträge
        poolclass=pool.NullPool, # Kein Connection-Pooling – jede Migration öffnet eine eigene Verbindung
    )

    with connectable.connect() as connection:  # Öffnet eine echte Datenbankverbindung
        context.configure(
            connection=connection,           # Gibt die Verbindung an den Alembic-Kontext weiter
            target_metadata=target_metadata, # Modell-Metadaten für den Schema-Vergleich
        )

        with context.begin_transaction():  # Öffnet eine Transaktion
            context.run_migrations()       # Führt die ausstehenden Migrationen aus


if context.is_offline_mode():  # Prüft, ob Alembic im Offline-Modus gestartet wurde
    run_migrations_offline()   # SQL-Skript-Ausgabe
else:
    run_migrations_online()    # Direkte Ausführung gegen die Datenbank
