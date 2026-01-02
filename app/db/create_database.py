"""Create the database tables.

This file can be run as a module (python -m app.db.create_database) or directly
as a script (python app/db/create_database.py) from the project root. When run
directly, the script will add the project root to sys.path so package imports
like `app.db.database` work.
"""

try:
	# Preferred when executed as a package: python -m app.db.create_database
	from app.db.database import engine
	from app.db.models import Base
except ModuleNotFoundError:
	# Fallback when executed directly: python app/db/create_database.py
	import sys
	import os

	project_root = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
	if project_root not in sys.path:
		sys.path.insert(0, project_root)

	from app.db.database import engine
	from app.db.models import Base


def main() -> None:
	Base.metadata.create_all(bind=engine)


if __name__ == "__main__":
	main()