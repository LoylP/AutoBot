from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from src.database import init_database, add_data_to_database, get_dskh_data, get_mail, save_mail_table
from src.search_engine import search_bm25, rerank_with_tfidf
import pytz
from datetime import datetime
import numpy as np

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

@app.post("/search")
async def search(request: QueryRequest):
    bm25_results = search_bm25(
        so_hop_dong=request.so_hop_dong,
        ma_trien_khai=request.ma_trien_khai,
        loai_dv=request.loai_dv,
        ten_khach_hang=request.ten_khach_hang,
        dia_chi_hd=request.dia_chi_hd
    )
    
    final_results = rerank_with_tfidf(
        bm25_results, 
        ten_khach_hang=request.ten_khach_hang, 
        dia_chi_hd=request.dia_chi_hd
    )
    
    for result in final_results:
        for key, value in result.items():
            if isinstance(value, np.integer):
                result[key] = int(value)

    return {"results": final_results}

@app.get("/get_danhsach")
async def show_dskh():
    dskh_df = get_dskh_data()
    return dskh_df.to_dict(orient="records")

@app.get("/get_mail")
async def show_mail():
    mail_df = get_mail()
    return mail_df.to_dict(orient="records")

if __name__== "__main__":
    import uvicorn
    uvicorn.run("app:app", host="0.0.0.0", port=8000)