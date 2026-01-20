from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .database import SessionLocal
from .db_models import Task
from .models import Task as TaskSchema

#Define the API router
router = APIRouter()

# Dependency to get the database session
def get_db():
    db = SessionLocal() # Create a new database session
    try:
        yield db # Yield the database session to the request handler
    finally:
        db.close()



# Define the API endpoints
@router.post("/tasks")
def create_task(task: TaskSchema, db: Session = Depends(get_db)): # Create a new task
    db_task = Task(
        title=task.title,
        description=task.description,
        completed=task.completed
    )
    db.add(db_task) # Add the new task to the database
    db.commit() # Commit the changes to the database
    db.refresh(db_task)
    return db_task





# Get all tasks
@router.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):# Get all tasks
    return db.query(Task).all()





# Get a specific task
@router.get("/tasks/{task_id}")
def get_task(task_id: int, db: Session = Depends(get_db)):# Get a specific task
    task = db.query(Task).filter(Task.id == task_id).first() # Retrieve the task by ID
    if not task:
        raise HTTPException(status_code=404, detail="Task not found") # Raise an error if the task is not found
    return task





# Update a specific task
@router.put("/tasks/{task_id}")
def update_task( # Update a specific task
    task_id: int,
    task: TaskSchema,
    db: Session = Depends(get_db)
):
    # Retrieve the task by ID
    db_task = db.query(Task).filter(Task.id == task_id).first()
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")# Raise an error if the task is not found
    db_task.title = task.title
    db_task.description = task.description
    db_task.completed = task.completed
    db.commit() # Commit the changes to the database
    db.refresh(db_task)
    return db_task





# Delete a specific task
@router.delete("/tasks/{task_id}")
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):
    db_task = db.query(Task).filter(Task.id == task_id).first() # Retrieve the task by ID

    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found") # Raise an error if the task is not found

    db.delete(db_task) # Delete the task from the database
    db.commit()
    return {"message": "Task deleted successfully"}