from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "User Activity Tracker API is running"}
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Data model: user activity ka structure
class Activity(BaseModel):
    user_id: int
    action: str

# Temporary storage: server running ke time tak data rahega
activities = []

# Root endpoint (Step 1)
@app.get("/")
def read_root():
    return {"message": "User Activity Tracker API is running"}

# Add activity (POST request)
@app.post("/add_activity/")
def add_activity(activity: Activity):
    activities.append(activity)  # Data store kar rahe
    return {"message": "Activity added successfully", "activity": activity}

# View all activities (GET request)
@app.get("/activities/")
def get_activities():
    return {"activities": activities}
from fastapi import FastAPI
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

app = FastAPI()

# Database setup
DATABASE_URL = "sqlite:///./activities.db"  # file name
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Database model
class ActivityDB(Base):
    __tablename__ = "activities"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer)
    action = Column(String)

# Create table
Base.metadata.create_all(bind=engine)

# Pydantic model (for request body)
class Activity(BaseModel):
    user_id: int
    action: str

# Root endpoint
@app.get("/")
def read_root():
    return {"message": "User Activity Tracker API is running"}

# Add activity
@app.post("/add_activity/")
def add_activity(activity: Activity):
    db = SessionLocal()
    db_activity = ActivityDB(user_id=activity.user_id, action=activity.action)
    db.add(db_activity)
    db.commit()
    db.refresh(db_activity)
    db.close()
    return {"message": "Activity added successfully", "activity": {"user_id": activity.user_id, "action": activity.action}}

# View all activities
@app.get("/activities/")
def get_activities():
    db = SessionLocal()
    activities = db.query(ActivityDB).all()
    db.close()
    return {"activities": [{"user_id": a.user_id, "action": a.action} for a in activities]}
