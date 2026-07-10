from fastapi import FastAPI, status, Depends
from database import Base, engine, get_db
from models import TeamModel
from sqlalchemy.orm import Session
from schemas import TeamCreateDTO
# from team_services import get_all_team
import team_services
# import models

app = FastAPI(
    title = "API QUẢN LÝ ĐỘI TUYỂN WORLD CUP"
)

Base.metadata.create_all(bind = engine)

@app.get("/")
def get_root():
    return "Server đang được khởi chạy"

# 1. API Lấy danh sách toàn bộ đội tuyển.
@app.get("/teams", tags=["Teams"], status_code=status.HTTP_200_OK)
def get_all_team(db: Session = Depends(get_db)):
    team_data = team_services.get_all_team(db)
    return {
        "message": "Lấy dữ liệu thành công",
        "data": team_data
    }

# 7. API Tìm kiếm gần đúng theo country_name.
@app.get("/teams/search", tags=["Teams"], status_code=status.HTTP_200_OK)
def search_team(name: str, db: Session = Depends(get_db)):
    team_data = team_services.search_team(db, name)
    return {
        "message": "Danh sách tên quốc gia đã tìm thấy",
        "data": team_data
    }

# 8. API Sắp xếp theo group_name (hỗ trợ asc hoặc desc).
@app.get("/teams/sort", tags=["Teams"], status_code=status.HTTP_200_OK)
def sort_team(sort_name: str = "desc", db: Session = Depends(get_db)):
    team_data = team_services.sort_team(db, sort_name)
    return {
        "message": "Đã sắp xếp thành công",
        "data": team_data
    }

# 2. API Lấy chi tiết đội tuyển theo ID (Lỗi 404 nếu không tồn tại).
@app.get("/teams/{team_id}", tags=["Teams"], status_code=status.HTTP_200_OK)
def get_team(team_id: int, db: Session = Depends(get_db)):
    team_data = team_services.get_team(db, team_id)
    return {
        "message": "Đã tìm thấy Team",
        "data": team_data
    }

#  4. API Thêm mới một đội tuyển.
@app.post("/teams", tags=["Teams"], status_code=status.HTTP_201_CREATED)
def create_team(team: TeamCreateDTO, db: Session = Depends(get_db)):
    team_data = team_services.create_team(db, team)
    return {
        "message": "Đã thêm dữ liệu thành công",
        "data": team_data
    }

# 5. API Cập nhật thông tin đội tuyển theo ID.
@app.put("/teams/{team_id}", tags=["Teams"], status_code=status.HTTP_200_OK)
def update_team(team: TeamCreateDTO, team_id: int, db: Session = Depends(get_db)):
    team_data = team_services.update_team(db, team, team_id)
    return {
        "message": "Đã cập nhật dữ liệu thành công",
        "data": team_data
    }

# 6. API Xóa đội tuyển theo ID.
@app.delete("/teams/{team_id}", tags=["Teams"], status_code=status.HTTP_200_OK)
def delete_team(team_id: int, db: Session = Depends(get_db)):
    team_data = team_services.delete_team(db, team_id)
    return {
        "message": "Đã xóa thành công",
        "data": team_data
    }

