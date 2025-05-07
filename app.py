from fastapi import FastAPI, Query, UploadFile, File, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from src.database import init_database, get_mail, save_mail_table, delete_mailID, get_history, change_status
from src.report_evaluate import classify_history_and_report
from src.classify import classify_service
import pytz
from typing import Optional
from datetime import datetime
import numpy as np
import pandas as pd
import pytz

# init_database()

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# print("Initializing database...")
# init_database()

class MailRequest(BaseModel):
    caseID: str
    title: str
    body: str

class ClassifyRequest(BaseModel):
    matched_keyword: Optional[str]
    classify_service: str
    source: Optional[str]

@app.get("/")
async def read_root():
    return {"message": "Welcome to the IHUB API!"}

@app.post("/add_mail")
async def add_mail(request: MailRequest):
    # Lấy thời gian hiện tại theo múi giờ Việt Nam
    vietnam_tz = pytz.timezone('Asia/Ho_Chi_Minh')
    date = datetime.now(vietnam_tz).strftime('%Y-%m-%d %H:%M:%S')

    # Lưu vào database
    save_mail_table(request.caseID, request.title, request.body, date)

    return {"message": "Mail saved successfully!", "date": date}

@app.post("/import_mails_from_file")
async def import_mail(file: UploadFile = File(...)):
    try:
        # Lấy định dạng file
        filename = file.filename.lower()
        if filename.endswith(".csv"):
            df = pd.read_csv(file.file)
        elif filename.endswith(".xlsx"):
            df = pd.read_excel(file.file)
        else:
            return {"error": "Unsupported file format. Please upload a .csv or .xlsx file."}

        # Lấy timestamp hiện tại theo múi giờ Việt Nam
        vietnam_tz = pytz.timezone('Asia/Ho_Chi_Minh')
        date = datetime.now(vietnam_tz).strftime('%Y-%m-%d %H:%M:%S')

        # Kiểm tra cột bắt buộc
        required_cols = {"CaseID", "Title", "Body"}
        if not required_cols.issubset(df.columns):
            return {"error": "File must contain columns: Mail, Title, Body"}

        # Lưu từng dòng
        for _, row in df.iterrows():
            save_mail_table(row["CaseID"], row["Title"], row["Body"], date)

        return {
            "message": f"Imported {len(df)} mails successfully!",
            "timestamp": date
        }

    except Exception as e:
        return {"error": str(e)}

# @app.post("/change_status_request")
# async def change_status_request(mail_id: str, cmt: str, status: str):
#     vietnam_tz = pytz.timezone('Asia/Ho_Chi_Minh')
#     date = datetime.now(vietnam_tz).strftime('%Y-%m-%d %H:%M:%S')

#     change_status(mail_id, cmt, date, status)

#     return {"message": "Change Status Request!", "date": date}

@app.get("/change_status_request")
async def change_status_request(
    mail_id: str = Query(...),
    cmt: str = Query(""),
    status: str = Query(...)
):
    vietnam_tz = pytz.timezone('Asia/Ho_Chi_Minh')
    date = datetime.now(vietnam_tz).strftime('%Y-%m-%d %H:%M:%S')

    change_status(mail_id, cmt, date, status)

    return {"message": "Change Status Request!", "date": date}

@app.get("/classify")
async def classify(
    input_title: Optional[str] = Query("", description="Tiêu đề mail"),
    input_content: Optional[str] = Query("", description="Nội dung mail"),
    caseID: Optional[str] = Query("", description="CaseID"),
):

    result = classify_service(input_title, input_content, caseID)
    return result


@app.get("/get_mail")
async def show_mail():
    mail_df = get_mail()
    mail_df = mail_df.sort_values(by="date", ascending=False)
    return mail_df.to_dict(orient="records")

@app.get("/get_history")
async def show_history():
    history_df = get_history()
    history_df = history_df.sort_values(by="timestamp", ascending=False)
    return history_df.to_dict(orient="records")

@app.get("/get_reports")
async def show_reports():
    history_df = get_history()
    df_result, df_eval = classify_history_and_report(history_df)
    
    # Bắt buộc: Xử lý NaN/inf để tránh lỗi JSON
    df_eval = df_eval.replace({np.nan: None, np.inf: None, -np.inf: None})
    df_result = df_result.replace({np.nan: None, np.inf: None, -np.inf: None})
    
    return {
        "classified_data": df_result.to_dict(orient="records"),
        "evaluation_report": df_eval.to_dict(orient="records")
    }

@app.delete("/delete_mail")
async def delete_mail(mail_id: str):

    vietnam_tz = pytz.timezone('Asia/Ho_Chi_Minh')
    date = datetime.now(vietnam_tz).strftime('%Y-%m-%d %H:%M:%S')

    delete_mailID(mail_id, date)

    return {"message": "Mail deleted successfully!", "date": date}

if __name__== "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000)