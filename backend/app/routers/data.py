"""Phase 1 / Task 6: endpoints the frontend uses to show what data we have."""
from fastapi import APIRouter

router = APIRouter(tags=["data"])


@router.get("/coverage")
def coverage():
    """Return {first_date, last_date, n_days, n_rows} from fno_daily. Stub until Task 6."""
    return {"first_date": None, "last_date": None, "n_days": 0, "n_rows": 0}
