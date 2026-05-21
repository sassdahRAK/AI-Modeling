from fastapi import FastAPI
from fastapi.responses import Response

app = FastAPI()

@app.get("/")
def root():
    return {"message": {"my first api!"}}

@app.get("/csv")
def get_csv():
    csv_content = (
        "procude,price,stroc \n"
        "Laptop,999,42 \n"
        "mouse,29,150 "
    )
    return Response(
        content=csv_content,
        media_type="text/csv",
        headers={"Content-Disposition":"attachment;"
                 "filename=data.csv"
            }
    )