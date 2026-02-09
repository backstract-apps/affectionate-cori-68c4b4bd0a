

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-59e5d449924849f085d1b073bdf1c806-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzA2MTcwNjgsInAiOnsicm9hIjp7Im5zIjpbIjcwMDk0YmQ3LTk2NzAtNDEzYi1hNWI0LWYxOGZiY2VlMjJmOSJdfSwicnciOnsibnMiOlsiNzAwOTRiZDctOTY3MC00MTNiLWE1YjQtZjE4ZmJjZWUyMmY5Il19fSwicmlkIjoiNTUxNTA3ZWMtMmFlZC00Y2VlLTlhOGEtNTUxMWRlYjMyNzUxIn0.T3F69yiojiwtSo1_irBapUp5hTou0izIMowg86L8_ZaBy20wlojm3JR7U-TumSu4EMvuOvkQa6mMwf_8U4YsDA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

