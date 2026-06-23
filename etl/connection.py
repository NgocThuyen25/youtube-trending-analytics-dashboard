from sqlalchemy import create_engine

engine = create_engine(
    mysql+pymysql://username:password@localhost/youtube_dw
)

connection = engine.connect()

print("Connected successfully!")