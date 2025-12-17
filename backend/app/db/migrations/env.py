from __future__ import with_statement
from alembic import context
from sqlalchemy import engine_from_config, pool
from logging.config import fileConfig

# --- PATH FIX: Crucial for finding the 'app' module ---
import sys
import os

# We calculate the path to the directory *containing* the 'backend' folder,
# which is the project root (up three levels from env.py).
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))

# Add the project root directory to the system path
if project_root not in sys.path:
    sys.path.append(project_root)
    
# Ensure the package root is importable and import the single models module
# The project places models in `app/models.py` which registers tables on the SQLAlchemy `db` object.
import app.models

# --- Setup the Flask Application Context ---
target_metadata = None # Initialize target_metadata

# Set your target metadata here (should be imported from your models).
# We try to import using the absolute path structure first (e.g., when run from project root)
# and fall back to the direct 'app' package import (e.g., when run from within the backend dir).
try:
    # This should now work, as the project root is on the path.
    from backend.app import create_app 
    app = create_app()
    # models are defined in backend/app/models.py and expose a `db` object
    from app.models import db as flask_db
    target_metadata = flask_db.metadata
    # Explicitly import all model modules so their Table objects are registered
    import app.models.user
    import app.models.task
    import app.models.resume
    import app.models.progress
    import app.models.recommendation
    
except ImportError as e:
    # Fallback to the direct import structure
    try:
        from app.main import create_app
        app = create_app()
        from app.models import db as flask_db
        target_metadata = flask_db.metadata

        # Explicitly import all model modules so their Table objects are registered
        import app.models.user
        import app.models.task
        import app.models.resume
        import app.models.progress
        import app.models.recommendation
        # Note: Removed the non-existent 'schedule' model import
        
    except ImportError as e_fallback:
        print(f"ERROR: Failed to import application module 'app': {e_fallback}")
        print("Please ensure your 'app' module is correctly structured and on the Python path.")
        # If the fallback still fails, raise the error for visibility
        raise e_fallback
        
# This block is for Alembic's default configuration settings
config = context.config

# Interpret the config file for Python logging.
fileConfig(config.config_file_name, disable_existing_loggers=False)

# ... (rest of the file content for run_migrations_offline and run_migrations_online functions)

def run_migrations_offline():
    # ... (function body for offline migrations)
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url, target_metadata=target_metadata, literal_binds=True)

    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online():
    # ... (function body for online migrations)
    engine = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix='sqlalchemy.',
        poolclass=pool.NullPool)

    connection = engine.connect()
    context.configure(
        connection=connection,
        target_metadata=target_metadata
    )

    try:
        with context.begin_transaction():
            context.run_migrations()
    finally:
        connection.close()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()