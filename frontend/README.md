docker-compose up -d
cd backend
uv run alembic upgrade head
uv run main.py
cd ../frontend
npm i
npm run dev 

------
עדכון DB
tag = Column(String, nullable=True) // הוספה לMODELS
alembic revision --autogenerate -m "add tag field to todos" // עדכון
pip install psycopg2-binary

class TodoSchema(BaseModel):
    title: str
    description: str | None = None
    completed: bool = False
    tag: str | None = None

alembic upgrade head

