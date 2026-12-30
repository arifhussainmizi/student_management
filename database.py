from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# mysql+pymysql://<user>:<password>@<host>:<port>/<database>
#DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/student_mgmt"
DATABASE_URL = "postgresql+psycopg2://student_database_n4bn_user:y47C9dk2C6Kf8aokzookRx2KfFUGNQwO@dpg-dcq9mcdg1s2s73fl3rl0-a.oregon-postgres.render.com/student_database_n4bn"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
