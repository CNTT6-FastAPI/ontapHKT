from sqlalchemy.orm import Session
from models import TeamModel
from fastapi import HTTPException
from schemas import TeamCreateDTO
from sqlalchemy.exc import SQLAlchemyError

#1. Lấy danh sách toàn bộ đội tuyển.
def get_all_team(db: Session):
    return db.query(TeamModel).all()

# 2. Lấy chi tiết đội tuyển theo ID (Lỗi 404 nếu không tồn tại).
def get_team(db: Session, team_id: int):
    result = db.query(TeamModel).filter(TeamModel.id == team_id).first()
    if result is None:
        raise HTTPException(status_code=404, detail="ID Team không tìm thấy")
    return result

# 4. Thêm mới một đội tuyển.
def create_team(db: Session, team: TeamCreateDTO):
    try:
        new_team = TeamModel(
            country_name = team.country_name,
            coach_name = team.coach_name,
            group_name = team.group_name
        )
        db.add(new_team)
        db.commit()
        db.refresh(new_team)
        return new_team
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Lỗi database không xác định")
    
# 5. Cập nhật thông tin đội tuyển theo ID.
def update_team(db: Session, team: TeamCreateDTO, team_id: int):
    try:
        find_team = get_team(db, team_id)
        find_team.country_name = team.country_name
        find_team.coach_name = team.coach_name
        find_team.group_name = team.group_name
        db.commit()
        db.refresh(find_team)
        return find_team
    except SQLAlchemyError:
        db.rollback()
        raise HTTPException(status_code=500, detail="Lỗi database không xác định")

# 6. Xóa đội tuyển theo ID.
def delete_team(db: Session, team_id: int):
    find_team = get_team(db, team_id)
    db.delete(find_team)
    db.commit()
    return find_team

# 7. Tìm kiếm gần đúng theo country_name.
def search_team(db: Session, name: str):
    return db.query(TeamModel).filter(TeamModel.country_name.like(f"%{name}%")).all()

# 8. Sắp xếp theo group_name (hỗ trợ asc hoặc desc).
def sort_team(db: Session, sort_name: str = "desc"):
    query = db.query(TeamModel)
    if sort_name == "asc":
        return query.order_by(TeamModel.group_name.asc()).all()
    return query.order_by(TeamModel.group_name.desc()).all()