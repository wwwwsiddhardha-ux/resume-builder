# D:\work\Deals project\resume-builder\backend\app\models\__init__.py

# Only keep the lines needed to export 'db' for env.py (no model imports)
from app.db.base import Base

# Export the Base class as 'db' for env.py to use (since env.py needs db.metadata)
db = Base