import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from Core.database import Base  # مدل‌هات اینجا تعریف شدن
from sqlalchemy import text,inspect
from modals import Users,Words

# اتصال به دیتابیس‌ها
SQLALCHEMY_DATABASE_URI = f"postgresql://{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}@{os.getenv('DB_HOST')}/{os.getenv('DB_NAME')}"
pengine = create_engine(SQLALCHEMY_DATABASE_URI)
sqlite_engine = create_engine("sqlite:///wordloop.db")

# ساخت جداول در SQLite بر اساس مدل‌های پایتون
Base.metadata.create_all(bind=sqlite_engine)

# سشن‌ها
PostgresSession = sessionmaker(bind=pengine)
SQLiteSession = sessionmaker(bind=sqlite_engine)

pg_session = PostgresSession()
sqlite_session = SQLiteSession()

# حالا اطلاعات رو منتقل کن
from sqlalchemy import inspect

inspector = inspect(pengine)
for table_name in inspector.get_table_names():
    rows = pg_session.execute(text(f'SELECT * FROM "{table_name}"')).fetchall()
    if rows:
        for row in rows:
            row_dict = dict(row._mapping)
            sqlite_session.execute(
    text(f'INSERT INTO "{table_name}" ({",".join(row_dict.keys())}) VALUES ({",".join([":"+key for key in row_dict.keys()])})'),
    row_dict
)


sqlite_session.commit()
pg_session.close()
sqlite_session.close()
print("✅ انتقال با موفقیت انجام شد")
