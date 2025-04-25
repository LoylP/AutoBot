from fastapi import FastAPI, Query, UploadFile, File, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from src.database import init_database, get_dskh_data, get_mail, save_mail_table, delete_mailID, get_history, finish_mail, transfer_mail
from src.report_evaluate import classify_history_and_report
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
    mail: EmailStr
    title: str
    body: str

class QueryRequest(BaseModel):
    so_hop_dong: str = ""
    ma_trien_khai: str = ""
    loai_dv: str = ""
    ten_khach_hang: str = ""
    dia_chi_hd: str = ""

@app.get("/")
async def read_root():
    return {"message": "Welcome to the IHUB API!"}

@app.post("/add_mail")
async def add_mail(request: MailRequest):
    # Lấy thời gian hiện tại theo múi giờ Việt Nam
    vietnam_tz = pytz.timezone('Asia/Ho_Chi_Minh')
    date = datetime.now(vietnam_tz).strftime('%Y-%m-%d %H:%M:%S')

    # Lưu vào database
    save_mail_table(request.mail, request.title, request.body, date)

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
        required_cols = {"Mail", "Title", "Body"}
        if not required_cols.issubset(df.columns):
            return {"error": "File must contain columns: Mail, Title, Body"}

        # Lưu từng dòng
        for _, row in df.iterrows():
            save_mail_table(row["Mail"], row["Title"], row["Body"], date)

        return {
            "message": f"Imported {len(df)} mails successfully!",
            "timestamp": date
        }

    except Exception as e:
        return {"error": str(e)}

@app.post("/finished_mail_request")
async def finished_mail_request(mail_id: str, cmt: str):
    # Lấy thời gian hiện tại theo múi giờ Việt Nam
    vietnam_tz = pytz.timezone('Asia/Ho_Chi_Minh')
    date = datetime.now(vietnam_tz).strftime('%Y-%m-%d %H:%M:%S')

    finish_mail(mail_id, cmt, date)

    return {"message": "Request finished!", "date": date}

@app.post("/transfer_mail_request")
async def transfer_mail_request(mail_id: str, cmt: str):
    # Lấy thời gian hiện tại theo múi giờ Việt Nam
    vietnam_tz = pytz.timezone('Asia/Ho_Chi_Minh')
    date = datetime.now(vietnam_tz).strftime('%Y-%m-%d %H:%M:%S')

    transfer_mail(mail_id, cmt, date)

    return {"message": "Transfer Request!", "date": date}

# @app.get("/search")
# async def search(
#     so_hop_dong: Optional[str] = Query(None),
#     ma_trien_khai: Optional[str] = Query(None),
#     loai_dv: Optional[str] = Query(None),
#     ten_khach_hang: Optional[str] = Query(None),
#     dia_chi_hd: Optional[str] = Query(None),
# ):
#     bm25_results = search_bm25(
#         so_hop_dong=so_hop_dong,
#         ma_trien_khai=ma_trien_khai,
#         loai_dv=loai_dv
#     )
    
#     final_results = rerank_with_tfidf(
#         bm25_results, 
#         ten_khach_hang=ten_khach_hang, 
#         dia_chi_hd=dia_chi_hd
#     )
    
#     for result in final_results:
#         for key, value in result.items():
#             if isinstance(value, np.integer):
#                 result[key] = int(value)

#     return {"results": final_results}

@app.get("/get_danhsach")
async def show_dskh():
    dskh_df = get_dskh_data()
    return dskh_df.to_dict(orient="records")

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