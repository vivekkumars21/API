from fastapi import FastAPI, HTTPException, Path, Query
import json

app = FastAPI()


@app.get("/")
def greet():
    return {"Hello, welcome to fastapi server"}


@app.get("/home")
def hello():
    return {"Hello welcome to new home page"}


def load_data():
    with open("student.json", "r") as file:
        return json.load(file)


@app.get("/students")
def get_student_data():
    return load_data()


@app.get("/students/{student_id}")  # path parameter is use to requirement nd example
def student_search(
    student_id: str = Path(..., description="The ID of the student ", example="S001")
):
    data = load_data()
    if student_id not in data:
        raise HTTPException(
            status_code=404, detail=f"'{student_id}' is not existed in data"
        )
    return data[student_id]


@app.get("/filter")
def filter_data(course: str = Query(None)):
    data = load_data()
    if course is None:
        return data

    filtered = {}

    for student_id, info in data.items():
        if info["course"].lower() == course.lower():
            filtered[student_id] = info
    return filtered


sort_fields = ["marks", "age", "course"]
sort_order = ["asc", "desc"]
data = load_data()


@app.get("/sort")
def sort_students(
    sort_by: str = Query(None, description="Sort students by age, marks"),
    order: str = Query(None, description="asc or desc"),
):
    if sort_by not in sort_fields:
        raise HTTPException(
            status_code=404, detail=f"Invalid sort by {sort_by} choose {sort_fields}"
        )
    if order not in sort_order:
        raise HTTPException(
            status_code=404, detail="Invalid sort by {order} choose {sort_order}"
        )
    student = []

    for student_id, info in data.items():
        info["id"] = student_id
        student.append(info)

    reverse = order == "desc"
    sorted_student = sorted(student, key=lambda s: s[sort_by], reverse=reverse)

    return sorted_student
